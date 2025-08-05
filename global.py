import os
from dotenv import load_dotenv
# download command   uv add python-dotenv
from agents import Agent, Runner, OpenAIChatCompletionsModel,set_default_openai_client , set_default_openai_api, RunConfig, AsyncOpenAI, set_tracing_disabled
# module download  uv add openai-agents
import asyncio

#load ka function chaly gy jo env sy keys ly ay ga
# create env file and key  open router ki ya openai ki key
#open router free llm use

#----------api key--------------
load_dotenv()

# save oen router key ko variable m save kiya
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
# hide result time tracing error  set_tracing_disabled ki class ko disabled kr dygay
set_tracing_disabled(disabled=True)
set_default_openai_api("chat_completions")



# agr key na ho to us ky liay error banaya
if not OPENROUTER_API_KEY:
    raise ValueError("OPENROUTER_API_KEY is not set")

#-------agent making------------

# agent ki class sy agent banaya and import kiya
# agentic loop Runner chalwata hai
# open router ka use karahy is liay OpenAIChatCompletionsModel dy rahy import m
# agent level  >>>>   means openai_client ki setting karna configuration setting karna yani agent ky level pr setting karna
#  openai_client ko variable m rakh diya 
# client m jis provider sy agent araha h us ki configuration setting m bata rahy 
# yaha bhi class lagty hai AsyncOpenAI
# is m details likhty
# base_url main open router ky server ki location batani h 
# search open router base_url on google

#================changing according to sir zia repo=====================

client = AsyncOpenAI(
    api_key=OPENROUTER_API_KEY,
    base_url="https://openrouter.ai/api/v1",
 )

set_default_openai_client(client)

agent = Agent(
    name="my_agent",
    instructions="You are a helpful assistant",
    model=OpenAIChatCompletionsModel(model="google/gemini-2.0-flash-exp:free", openai_client=client)
)



#--------------------running agent----------------

# runner m agent ka name daity
# or apna prompt daity 
# runner ko thora slow chalny ky liay hota hai
# Runner.run_sync
# Runner.run is used for multy agents  
# single agent used Runner.run_sync ko func m band ki zarorat ni hoty is liay run kypractice rakhy
# error jo upper nechy dy raha us ky liay

#runner m model diya changing
# 


    
 
jawab =  Runner.run_sync(agent, "What is your name?")

print(jawab.final_output)


