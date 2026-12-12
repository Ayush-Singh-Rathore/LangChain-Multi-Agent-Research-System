from langchain.agents import create_agent
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from src.tools.tools import web_search, scrape_url
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-120b",temperature=0.0)


# Agent - 1
# Search agent

def build_search_agent():
    return create_agent(
        model = llm,
        tools = [web_search],
        system_prompt = "You are a helpful assistant that can search the web for recent and reliable information on a topic and provides url to another another agent which will scrap the urls proided from here and generte relevant information.",
    )

# Agent - 2
# Reader Agent

def build_reader_agent():
    return create_agent(
        model = llm,
        tools = [scrape_url],
        system_prompt = "You are a helpful assistant that can read and extract clean readable content from URLs.",
    )

# writer chain

writer_prompt = ChatPromptTemplate.from_messages([
    ("system","you are an expert research writer. Write clear, structured and insightful reporst."),
    ("human","""create a detiled report on the following topic below. 
    
    Topic: {topic}

    Research Gathered: {research}

    structure the report as:
    - Introduction
    - Key Findings (mininum 3 well-explained poibts)
    - conclusion
    - sources (list all URLs found in the research)


    Be deatiled, factual and professional""")
])

writer_chain = writer_prompt | llm | StrOutputParser() 


#critic chain
critic_prompt = ChatPromptTemplate.from_messages([
     ("system", "You are a sharp and constructive research critic. Be honest and specific."),
    ("human", """Review the research report below and evaluate it strictly.

  eport:
  {report}

  Respond in this exact format:

  Score: X/10
  Strengths:
  - ...
  - ...

  Areas to Improve:
  - ...
  - ...

  One line verdict:
  ..."""),
])

critic_chain = critic_prompt | llm | StrOutputParser()
  

