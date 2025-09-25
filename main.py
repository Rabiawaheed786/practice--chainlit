import os #operating system kisi file k nakle sakta or file ja sakta ha
from dotenv import load_dotenv #environment variable ko load karne k liYE
from agents import Agent, OpenAIChatCompletionsModel ,AsyncOpenAI,Runner, set_tracing_disabled
import chainlit as cl 

#step 1:load Api Key from
load_dotenv() #load the environment variables from .env file
set_tracing_disabled(disabled=True)
OPEN_ROUTER_API_KEY = os.getenv("OPEN_ROUTER_API_KEY") 

history = []
#--------------------------------------


client = AsyncOpenAI(
    api_key=OPEN_ROUTER_API_KEY,
    base_url="https://openrouter.ai/api/v1",
    )

agent = Agent(
    model= OpenAIChatCompletionsModel(model="deepseek/deepseek-r1:free", openai_client=client),
    name="my_agent",
    instructions="you are a helpful assistant",
)

@cl.on_message
async def main(message: cl.Message):
    ui_question = message.content
    
    history.append({"role": "user", "content": ui_question})

    jawab = Runner.run_sync(agent, history)
    history.append({"role": "assistant", "content": jawab.final_output})

    await cl.message(content=jawab.final_output).send()