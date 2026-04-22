# youtube\_thumbnail\_app-2026-04-05\_12-03-06-raw

[00:00:00] 


## AI Thumbnail App Demo

**James:** Hello and welcome back to Just Code It. Today we're gonna be creating a Streamlet app that takes in a transcript and creates thumbnails using AI models. Specifically, we're using a Ollama for the text, creating the prompt to create the image, and then using OpenAI to create the actual image. Over on the right side is the finished app.

Let's just do an example. We're just gonna take this sample transcript and press generate. It's gonna generate two thumbnails. The first thing the app does is takes the transcript and uses the text model to create prompts. So it's gonna create two prompts for each thumbnail.

Then it's gonna pass those prompts onto the image model to actually generate the thumbnail. It takes a bit of time to run because it's using a image [00:01:00] generation model. Those typically take a lot longer to run than just text transcription or text generation models. 


## Speed Costs Setup Tips

**James:** If you wanna run it faster, I would suggest actually just doing one thumbnail and also the image. And also the image model does cost money, so just keep that in mind. It uses the environment variable. OpenAI API key from your NV file loads that in as your OpenAI API Key to then use the image GPT image model 1.5.

But it's taking a while to run.

I ended up going back and just running it with a single thumbnail just to make it run a bit faster. Once it runs, you'll see this right here, which gives you the actual prompt that it passes to the image generation model. I added this because it can be nice to grab this and throw it in catchy BT or Gemini to [00:02:00] get more images, but I'm using this just to illustrate that.

Then it gives us the image that it generated or the thumbnail right there. And a download button to actually download the image. 


## Model Options Future Plans

**James:** You can change the text model. This is a Ollama text model, so if you have a Ollama, you can use any text model that you want to create the prompts. This text model right here creates this prompt, and then 

You can also use a different GPT image model if you want to, but it just has to be an OpenAI image model. Another thing that you could do is change this to Nana Banana. I might actually do a follow-up video to this, changing this to Nana Banana,

please comment down below and,let me know if you want me to do this Same thing with any other models. I'm also planning on doing the same app, but With local [00:03:00] only models. So let me know down below if you're interested in that. Also, if you do enjoy this video, please and subscribe.

It really does help out the channel, but let's actually jump into coding this app.


## Build Streamlit UI First

**James:** To start out with this app, we're actually gonna scroll all the way to the bottom to this main method and paste in this,but this actually generates all of the UI components and we wanna do that first so we can actually see some of this important information. Let's.

Move this over a bit. Make this a bit smaller. We wanna see more of the actual code zoom in a bit.

What the main method does, it first sets up a page config, and then the title for the page, as well as this caption right below. Then it creates the sidebar the input number for how many thumbnails to generate. You can set a value. I have the default value to one for this example, but you can set it to anything and the max [00:04:00] value is six.

Then you can do this text input, which grabs the text model from the environment variable. If it's there, if it's not there, it's then gonna grab. So we're gonna pass it in a default alama model or if you have in your environment variables text model, it will grab that same for image model, it will use GBT image 1.5.

As the default or use a image model from your environment variables. Finally, we're just gonna add some markdown. That is the sidebar. 


## Button Results Layout

**James:** Then we're gonna go to the transcript area. That's this text area right here, height of one eight or two 80, and then the placeholder is the placeholder within the text field.

Moving down a bit more, we're gonna look at the generate button, that's this button right here, and define it as the generate. And once the generate is clicked. [00:05:00] So if generate is clicked, we then build the graph, which we haven't created yet. Show a progress bar, which just shows a spinner. Then grab the graph and invoke it.

Which produces the outcomes, or this runs the whole graph that we created. then, after that, we just show another progress done and create a subheader comments.

Moving down though, we have this subheader and then we iterate over each image and the results, so we grab the results, iterate over each image. Then within each image we create an expander and write the prompt that's shown.

After that, we then iterate over the images again and actually display the thumbnail. We're gonna create a two columns. So if we had two set for the number of thumbnails, we will see the images right by each other, but [00:06:00] because there's only one, it just shows up as half the page.

But we're gonna iterate over each image, grab the image bites. And display them using St image. Give it the image bites and then the caption width is gonna be content, and the download button is gonna go right under that. And that's the download button where we're gonna download the image bites, and then it's gonna be saved as thumbnail index and then PNG.

Giving it the type PNG, and it's gonna be stretch. So here you can see the button stretches across the whole column. That is it though, for the main method. Now we can go back up to the top Start going through how to actually code up all the rest of this app. 


## Schemas Graph State

**James:** Now that we have the UI design, let's start out at the top where we do our transcript limit. This is just the total number of tokens or total [00:07:00] length of the transcript that we're gonna take in.

So if it's longer than this, we're just gonna cut off the end. This is just to make sure If you have a really long transcript, you don't run out of context window Then we're gonna define a structured output schema for a single thumbnail concept. How we do this is we're gonna first create these fields. Then we're gonna define a class called thumbnail ideas, which inherits base from pedantic. And what this does is it is a structured output schema for a single thumbnail concept where we have headline the hook for the thumbnail.

A dec, a description of the visualization, the style of the thumbnail, and then the full prompt for each thumbnail. Also add the description so the AI model knows what each one of these is, so it uses this description to then generate the text for the headline. So for instance, we [00:08:00] use the description, short overlay text.

Two to five words as the prompt for what goes here in the LLM. We'll explain that more further down in this code, but that's what the thumbnail idea class does.

Then we have another class called Thumbnail Plan.

What the thumbnail plan is a list of thumbnail ideas. So here we have a list of unique thumbnail concepts as the description, and it's a field. Moving further down, we have another class called App State. This is for LangGraph, where we're gonna be using the app state.

I forgot to mention this previously, but we're using LangChain and LangGraph as the agent or workflow or agent framework. And as you've probably know, LangGraph uses graph states in order to keep track of all the information [00:09:00] going from node to node.

So this graph state has to start with. This graph state is extremely important and it contains everything we need for our lane graph. So we have our transcript, our count, which is the number of thumbnails. Then the ideas, which is the list of thumbnail concepts, and then the images, which is the list of images that the AI model generates, Next up we're gonna do get text model, which returns a chat o Ollama. 


## Text Image Clients

**James:** If you wanna use open AI's model, you can change this with chat OpenAI and then just switch up this a bit. But for now, we're just gonna do chat A Ollama. the model is gonna be Gemini four, which is actually a brand new model.

And then the 2 billion parameter one, the temperature's gonna be high because we want it to be creative with the thumbnail prompts. Then the base URL is gonna be an environment variable or a local host, 1 1 4, 3 4, which is the [00:10:00] default for a LLama.

Next we have get image client, which is the image generation model. Here, we're grabbing OpenAI, getting our OpenAI. After creating the get text model, we're gonna do the get image client, which is the OpenAI client for generating images. then we're gonna return the OpenAI and pass it the API key.

That's it for that method.

Moving down to the model, initial model initialization. We have the get text model, which gets the chat a Ollama. You can switch this out with chat OpenAI if you want to, and just change out the text model name. We're gonna create this with a high temperature because we want it to be creative with generating these prompts for the image model.

Then we're gonna create the image model, which is OpenAI and pass it the OpenAI API key. 


## Plan Thumbnail Prompts

**James:** [00:11:00] Moving down a bit more, we have this next method, which is plan thumbnails.

After initializing, the AI models we're then gonna go down and start creating these graph nodes. The first one is planned thumbnails. This actually creates the thumbnail ideas. What we're doing up here is we're gonna create a planner and set it equal to get text model, which is the text model with structured output.

So we're gonna create a structured output and pass it the thumbnail plan, which is that output schema that we created above JSON output schema. Then we're gonna grab the transcript from the state and limit it to the transcript limit, After that, we're gonna define our prompt, which is just gonna be some general prompt information for the how to create the thumbnail idea. We're gonna pass it, the transcript, and we're also, gonna pass it the state dot [00:12:00] count, so the number of unique thumbnails it needs to generate. After that, we're gonna do planner dot invoke the prompt, which will generate results from the text model.

Then we're gonna iterate over each of the ideas then we're gonna set ideas, which is a list of ideas set equal to all of the ideas within the state dot count.

After we get the results, we're gonna iterate over it and grab all the ideas and pass them back and add them to the state where we're gonna do the ideas set to ideas within the state graph. 


## Render Images Node

**James:** moving down a bit more, we're going to create another graph node, which is render thumbnails. What this does is actually generates the thumbnail image given the plan here, we're grabbing that image client. Setting outputs equal to an empty list, used [00:13:00] headlines equal to an empty list.

And then what we're gonna do is iterate over enumerate over the state ideas, which we defined up here. So that's each one of those ideas. And if you remember, the ideas are those thumbnail plans. And for each one of those thumbnail plans, we're gonna do.

As we iterate over these ideas, we're gonna do this note just to make sure that we don't reuse the headlines, and then we're gonna create our image prompt. And this is the prompt where we're gonna give it the headline, which is the idea, visual and idea style with the final one as the idea prompt.

Then at the end, we're gonna just tell it. Don't use these previous headlines and give it all the previous headlines. Finally, after we get done creating the image prompt, we're then gonna do client, which is the image client, so OpenAI. Then we're gonna do images and generate, [00:14:00] pass it in the model, which is this model right here.

And then the image prompt, which is what we just created. Pass it in the landscape or the size and then the image quality set to medium, it's actually sent this to low. I think that should probably be a setting because we want this to run fast. So let's set this to low and then output format set to p and g.

I hope low is actually a,setting for that. Let's see.

Quality low. Cool. So set it to low if you want it to run a bit faster. Then we're gonna do outputs and append the outputs, which is gonna be index, which is the index of what image it's on. So it's gonna start at zero, go to one. I think I actually starts at one. So index will start at one, and then the headline.

Will be the index headline and all this information and it's appended to the outputs. After [00:15:00] that, we then update the used headlines for the next image, and finally we return the images, which is the outputs. So we return the list of images, which kind of has all the information for the images, but what we really use within this is this data for the image.


## Wire LangGraph Workflow

**James:** Next up we're gonna be creating our LangGraph graph. This graph is not gonna be super complex, but the graph is gonna create a state graph and use that. The graph is gonna start out with a state graph, like always and inherent from the app state, which is what we defined up at the top. Then we're gonna add a node called plan, which is gonna be the planned thumbnails, and add another node called render, which is gonna be the render thumbnails.

The two methods we just did. Then we're gonna set an entry point, which is plan, starting at plan. [00:16:00] And then we're gonna add a edge from plan to render and then render to end. Finally, we're gonna compile that graph and return it. Moving down, we then hit the main method, which we went over previously.

But like I said, it has all the other information. The only big one is we build this graph and then we invoke with all the other information and let's test out to make sure this actually works.


## Test Run Two Thumbnails

**James:** Let's copy that and paste it in here, and then process it.

Make this bigger like we did previously.

Okay, look at that. It actually created a thumbnail. And then let's try actually creating two thumbnails. Let's increase this to 30,000. And then let's create two thumbnails and generate.

Now it's gonna create two prompts using the transcript. And using those two different [00:17:00] prompts, it's then gonna create two different thumbnails using the plan thumbnail to create the prompts and then the render thumbnails to actually generate the thumbnails for each one of the plans.

It's gonna take a while for it to run, but there it runs and we have the image number one. And you can click download, which downloads it. 


## Bugs Wrap Up Next Steps

**James:** one of the errors or one of the bugs, with it. is if you click download, it resets. I guess I could fix that.

Let me know if you have any questions on how to create this app. I am going to also expand this app to use only local models, so a local image generation model as well as a Ollama to create the image. I'm also going to probably create another one of these videos where I expand this app into using.

A Ollama for the text model again, but then for the image model, I'm gonna use a local [00:18:00] model that you can run on A GPU to generate the image. It's probably not gonna be as good as GPT image or Geminis image, whatever. But it could be good for, prototyping your ideas and running it locally so you don't waste all this money.

And then actually. When you deploy it, you can switch it to GPT image or something like that. But let me know if you have any questions down below. I'll see you next time.

