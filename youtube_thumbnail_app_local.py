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
print(f"Using Ollama model: {OLLAMA_MODEL}")
IMAGE_DEVICE = os.getenv("IMAGE_DEVICE", "mps")


######################### Diffusion Pipeline Loader ############################
@st.cache_resource(show_spinner=False)
def load_pipeline(model_id, device):
    """Load and cache a text-to-image diffusion pipeline on the target device."""


########################## Thumbnail Planning ##################################
def plan_thumbnails(transcript, count):
    """Send the transcript to Ollama and return a list of thumbnail concepts."""


######################### Headline Overlay #####################################
def add_headline(image, headline):
    """Overlay a bold, centered headline with a semi-transparent backdrop."""


######################### Thumbnail Rendering ##################################
def render_thumbnail(idea, used):
    """Generate a thumbnail image from an idea dict using the local diffusion model."""


########################### Streamlit UI #######################################
def generate_thumbnails(transcript, count):
    """Generate and display thumbnails based on the transcript and desired count."""


def render_expander():
    """Render a Streamlit expander with configuration details and return the desired thumbnail count."""


def main():
    """Main Streamlit app function to orchestrate the thumbnail generation workflow."""


if __name__ == "__main__":
    main()
