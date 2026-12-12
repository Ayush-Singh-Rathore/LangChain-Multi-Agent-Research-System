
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
```

The main entry point is `app.py`. It collects a research topic and calls `run_research_pipeline()` from `src/pipeline/pipeline.py`. Results include search results, scraped content, the draft report, and critic feedback.

## Project Structure

```text
LangChain-Multi-Agent-Research-System/
├── app.py
├── requirements.txt
├── README.md
└── src/
    └── pipeline/
        └── pipeline.py
```

## Installation

### Prerequisites

- Python 3.11
- Conda or Miniconda
- Required LLM and search API keys

### 1. Clone the repository

```powershell
git clone <repository-url>
cd LangChain-Multi-Agent-Research-System
```

### 2. Create a Conda environment

```powershell
conda create -n langagent python=3.11 -y
```

### 3. Activate the environment

```powershell
conda activate langagent
```

### 4. Install dependencies

```powershell
pip install -r requirements.txt
```

### 5. Configure API keys

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_api_key
TAVILY_API_KEY=your_search_api_key
```

Use the environment variable names required by the services configured in the pipeline.

## Running the Application

```powershell
streamlit run app.py
```

Open `http://localhost:8501` in your browser, enter a research topic, and select **Start Research**.

The application displays:

1. Search agent results
2. Scraped content
3. Draft report
4. Critic feedback
5. Final report

## Downloading Reports

Select **Download Report** to save the final output as `research_report.md`.

## Contributing

Contributions are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Commit the changes.
4. Open a pull request.

## License

No license is currently specified. Add a `LICENSE` file before releasing or distributing the project publicly.

## Disclaimer

AI-generated reports may contain inaccurate or outdated information. Verify important claims against reliable source material.
