# LangChain Multi-Agent Research System

A Streamlit-based research assistant that uses multiple LangChain/LangGraph agents to search for information, collect content, generate reports, and provide critical feedback.

## Features

- Multi-agent research workflow
- Web search and source discovery
- Content scraping and processing
- AI-generated research reports
- Automated report critique
- Interactive pipeline results
- Markdown report downloads

## Technology Stack

- Python 3.11
- LangChain
- LangGraph
- Streamlit
- LLM APIs
- Web search and scraping tools
- Conda and pip

## Architecture

```text
User Input
    |
    v
Streamlit Application (app.py)
    |
    v
Research Pipeline
    |
    +--> Search Agent
    |    Finds relevant sources
    |
    +--> Reader Agent
    |    Scrapes and processes content
    |
    +--> Writer Agent
    |    Creates the research report
    |
    +--> Critic Agent
         Reviews the generated report
    |
    v
Report and Pipeline Details