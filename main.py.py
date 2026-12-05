import os
from dotenv import load_dotenv
from pydantic import BaseModel
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from langchain.agents import create_tool_calling_agent, AgentExecutor
from tools import search_tool, wiki_tool, save_tool

# Load the secret keys from the .env file
load_dotenv()

# Set up the Google Gemini LLM [The core AI model processing the text]
llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash") 

# Define the exact structure of the response we want
class ResearchResponse(BaseModel):
    topic: str
    summary: str
    sources: list[str]
    tools_used: list[str]

# Create the parser [A tool that organizes messy text into neat data] to force the output format
parser = PydanticOutputParser(pydantic_object=ResearchResponse)

# Give instructions to the AI
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a research assistant. Answer the user query and use the necessary tools. Wrap the output in this format and provide no other text: {format_instructions}"),
    ("placeholder", "{chat_history}"),
    ("user", "{query}"),
    ("placeholder", "{agent_scratchpad}"),
]).partial(format_instructions=parser.get_format_instructions())

# Put all tools in a list
tools = [search_tool, wiki_tool, save_tool]

# Create the agent and the engine that runs it
agent = create_tool_calling_agent(llm, prompt, tools)
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)

# Ask the user what they want
query = input("What can I help you research? ")

try:
    # Run the agent
    raw_response = agent_executor.invoke({"query": query})
    
    # Clean up the output using our parser
    output_text = raw_response.get("output", "")
    structured_response = parser.parse(output_text)
    
    # Print the clean output to the screen
    print("\n--- Final Research Output ---")
    print(f"Topic: {structured_response.topic}")
    print(f"Summary: {structured_response.summary}")
    print(f"Sources: {structured_response.sources}")
    print(f"Tools Used: {structured_response.tools_used}")
    
except Exception as e:
    print("Error understanding the AI response:", e)