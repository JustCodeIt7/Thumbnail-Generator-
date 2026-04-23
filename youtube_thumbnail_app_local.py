import io
import json
import os
import textwrap
import streamlit as st
from dotenv import load_dotenv
from langchain_ollama import ChatOllama
from PIL import ImageDraw, ImageFont, ImageStat
import torch
from diffusers import AutoPipelineForText2Image
############################# Constants & Config ###############################

load_dotenv()
TRANSCRIPT_LIMIT = 12000
IMAGE_SIZE = (1024, 576)
IDEA_KEYS = ("headline", "hook", "visual", "style", "prompt")
# prompthero/openjourney stabilityai/sd-turbo
DEFAULT_IMAGE_MODEL = os.getenv("IMAGE_MODEL_ID", "stabilityai/sd-turbo")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2:latest")
IMAGE_DEVICE = os.getenv("IMAGE_DEVICE", "mps")


######################### Diffusion Pipeline Loader ############################
@st.cache_resource(show_spinner=False)
def load_pipeline(model_id, device):
    """Load and cache a text-to-image diffusion pipeline on the target device."""
    # Use bfloat16 for MPS (Apple Silicon) and float16 for CUDA (NVIDIA) for optimal performance;
    dtype = torch.float16 if device == "cuda" else torch.float32
    # Load the diffusion pipeline with the specified model ID, data type, and device;
    pipe = AutoPipelineForText2Image.from_pretrained(model_id, torch_dtype=dtype, use_safetensors=True).to(device)
    # Enable attention slicing for MPS to reduce memory usage, which can help prevent blank outputs;
    if device == "mps":
        pipe.enable_attention_slicing()
    return pipe


########################## Thumbnail Planning ##################################
def plan_thumbnails(transcript, count):
    """Send the transcript to Ollama and return a list of thumbnail concepts."""

    prompt = f"""
    You are a YouTube thumbnail strategist. Given the transcript below, generate exactly {count} unique thumbnail ideas as a JSON array (no markdown, no prose). Each object must have these keys:
    - "headline": 2–5 punchy words (no generic titles)
    - "hook": The psychological trigger (one sentence)
    - "visual": Vivid scene description (subject, action, composition)
    - "style": Visual treatment (e.g. cinematic, pop-art, etc)
    - "prompt": Detailed image prompt for a diffusion model (lighting, color, mood, camera)

    Rules:
    - Each idea must be visually and emotionally distinct
    - No stock-photo clichés or repeated ideas
    - Do not include the video title
    - Base each idea on a different key moment from the transcript

    Transcript:
    {transcript[:TRANSCRIPT_LIMIT]}
    """.strip()
    # Invoke Ollama with a higher temperature for creative variety
    raw = ChatOllama(model=OLLAMA_MODEL, temperature=0.8, base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")).invoke(prompt).content

    # Parse the raw JSON response into a list of idea dicts, ensuring all required keys are present
    ideas = json.loads(raw)

    result = []
    # Clean and normalize the output to ensure all required keys are present and stripped of whitespace
    for idea in ideas:
        cleaned = {}
        # Ensure all keys are present and values are strings with whitespace stripped
        for k in IDEA_KEYS:
            # If a key is missing, use an empty string; otherwise, convert to string and strip whitespace
            cleaned[k] = str(idea[k]).strip()
        result.append(cleaned)
    return result


######################### Headline Overlay #####################################
def add_headline(image, headline):
    """Overlay a bold, centered headline with a semi-transparent backdrop."""
    image = image.convert("RGBA")
    draw = ImageDraw.Draw(image)
    # Use a large, clear font for the headline; adjust size based on image width
    font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", size=image.width // 12)
    # Wrap the headline text to multiple lines if it's too long
    text = textwrap.fill(headline.upper(), width=14)
    # Measure the text bounding box to center it
    left, top, right, bottom = draw.multiline_textbbox((0, 0), text, font=font, spacing=6, stroke_width=4)

    pad = 24
    # Center the text horizontally and position it near the bottom with some padding
    x = (image.width - (right - left)) // 2
    y = image.height - (bottom - top) - pad * 2

    # Draw a dark rounded rectangle behind the text for readability
    draw.rounded_rectangle(
        (pad, y - pad, image.width - pad, image.height - pad // 2),
        radius=18,
        fill=(0, 0, 0, 150),  # Semi-transparent black
    )
    # Render the headline with a black stroke for contrast
    draw.multiline_text(
        (x, y),
        text,
        font=font,
        fill="white",  # Bright white text for maximum contrast
        align="center",  # Center align the text
        spacing=6,  # Add spacing between lines if the headline wraps
        stroke_width=4,  # Add a bold stroke around the text for better readability against complex backgrounds
        stroke_fill="black",  # Stroke color to enhance text visibility on various backgrounds
    )
    return image.convert("RGB")


######################### Thumbnail Rendering ##################################
def render_thumbnail(idea, used):
    """Generate a thumbnail image from an idea dict using the local diffusion model."""
    model_id = DEFAULT_IMAGE_MODEL
    # Build a detailed prompt for the diffusion model
    prompt = f"""
    Create a polished, bold YouTube thumbnail background in 16:9.
    Main visual: {idea["visual"]}
    Style: {idea["style"]}
    Click hook: {idea["hook"]}
    Additional direction: {idea["prompt"]}
    Avoid text, letters, logos, watermarks, clutter, and repeated ideas.
    Do not copy these previous headlines: {", ".join(used) or "none"}
    """.strip()
    # Turbo models use fewer steps and zero guidance for speed
    turbo = "turbo" in model_id.lower()
    params = {
        "prompt": prompt,
        "negative_prompt": "text, letters, words, logo, watermark, blurry, clutter",
        "width": IMAGE_SIZE[0],
        "height": IMAGE_SIZE[1],
        "num_inference_steps": 4 if turbo else 24,
        "guidance_scale": 0.0 if turbo else 7.5,
    }
    # Attempt generation on preferred device, fall back to CPU if MPS produces blanks
    # device = image_device()
    device = IMAGE_DEVICE
    image = load_pipeline(model_id, device)(**params).images[0]

    # Composite the headline text onto the generated image
    # image = add_headline(image, idea["headline"])
    # Save the image to a bytes buffer for in-memory handling and return the idea dict with the prompt and PNG data
    buf = io.BytesIO()
    image.save(buf, format="PNG")
    return {**idea, "prompt": prompt, "png": buf.getvalue()}


########################### Streamlit UI #######################################
def generate_thumbnails(transcript, count):
    """Generate and display thumbnails based on the transcript and desired count."""
    # Step 1: Use Ollama to brainstorm thumbnail concepts
    with st.spinner("Planning thumbnail concepts with Ollama..."):
        ideas = plan_thumbnails(transcript.strip(), int(count))

    # Step 2: Render each concept through the diffusion pipeline
    progress = st.progress(0, text="Generating thumbnails locally...")
    images, used = [], []
    # Iterate through the planned ideas, render thumbnails, and track used headlines to ensure variety
    for i, idea in enumerate(ideas, start=1):
        # Render the thumbnail for the current idea, passing the list of used headlines to avoid repeats
        images.append(render_thumbnail(idea, used))
        used.append(idea["headline"])  # Track used headlines to avoid repeats
        progress.progress(i / len(ideas), text=f"Generating thumbnail {i}/{len(ideas)}...")
    progress.empty()

    # Display the creative rationale behind each thumbnail
    st.subheader("Concepts")

    # loop through the generated images and display their associated concepts in expanders for better organization
    for i, item in enumerate(images, start=1):
        # Use an expander for each thumbnail concept, showing the headline as the title and the hook, visual description, and prompt inside
        with st.expander(f"#{i} - {item['headline']}", expanded=False):
            st.write(f"**Hook:** {item['hook']}")
            st.write(f"**Visual:** {item['visual']}")
            st.code(item["prompt"], language="text")

    # Render final thumbnails in a 3-column grid with download buttons
    st.subheader("Generated thumbnails")
    cols = st.columns(2)  # Use 2 columns for better visibility of thumbnails

    # Cycle through the generated images and display them with captions and download buttons
    for i, item in enumerate(images):
        # use the modulo operator to cycle through the columns
        with cols[i % 2]:  # Cycle through columns for even distribution
            st.image(item["png"], caption=item["headline"], width="stretch")
            st.download_button(
                f"Download #{i + 1}",
                data=item["png"],
                file_name=f"thumbnail_{i + 1}.png",
                mime="image/png",
                width="stretch",
            )


def render_expander():
    """Render a Streamlit expander with configuration details and return the desired thumbnail count."""
    with st.expander("Configuration", expanded=False):
        # Allow users to specify the number of thumbnails, and display the active models and image device being used
        col1, col2 = st.columns(2)
        with col1:
            count = st.number_input("How many thumbnails?", min_value=1, max_value=6, value=3, step=1)
            st.text_input(
                "Ollama model",
                value=OLLAMA_MODEL,
                disabled=True,
            )

        with col2:
            st.text_input(
                "Image model",
                value=DEFAULT_IMAGE_MODEL,
                disabled=False,
            )
            st.caption(f"Image device: `{IMAGE_DEVICE}` (change via IMAGE_DEVICE env var)")
    return count


def main():
    """Main Streamlit app function to orchestrate the thumbnail generation workflow."""
    st.set_page_config(page_title="Local Thumbnail Generator", page_icon="🎬", layout="wide")
    st.title("🎬 Local YouTube Thumbnail Generator")

    # Sidebar: configuration controls (read-only display of active models)
    count = render_expander()
    # Main input area for the video transcript
    transcript = st.text_area(
        "YouTube video transcript",
        height=280,
        placeholder="Paste the full transcript here...",
    )

    ######################### Generation Workflow ##################################
    # Validate input and trigger thumbnail generation when the button is clicked
    if st.button("Generate thumbnails", type="primary", width="stretch"):
        # Validate that a transcript has been provided before proceeding
        if not transcript.strip():
            st.error("Please paste a transcript first.")
        else:
            generate_thumbnails(transcript, count)


if __name__ == "__main__":
    main()
