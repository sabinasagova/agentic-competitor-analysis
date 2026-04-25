# Agentic Competitor Analysis Workflow

## Overview
This project demonstrates a multi-agent AI workflow for competitor research. It orchestrates three specialized agents to:

1. Collect recent public information about a target company.
2. Analyze findings into strategic strengths and risks.
3. Generate an executive-ready Markdown report.

The implementation is designed as a practical example of agent orchestration, tool use, and report generation with Python.

## Agent Roles
The workflow uses a sequential CrewAI process with three agents:

- Scraper Agent: Searches the web for recent news, launches, and market updates.
- Analyst Agent: Produces structured strategic analysis from gathered facts.
- Editor Agent: Formats the final analysis into a polished Markdown report.

## Tech Stack
- Python 3
- CrewAI
- LangChain (`langchain-openai`, `langchain-community`)
- DuckDuckGo search tooling (`ddgs`)
- `python-dotenv` for environment variable management

## Project Structure
```text
.
|- main.py
|- README.md
`- requirements.txt
```

## Prerequisites
- Python 3.10+ recommended
- OpenAI API key

## Setup
1. Clone the repository:
```bash
git clone https://github.com/sabinasagova/agentic-competitor-analysis.git
cd agentic-competitor-analysis
```

2. Create and activate a virtual environment:
```bash
python3 -m venv .venv
source .venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create a `.env` file in the project root:
```env
OPENAI_API_KEY=your_api_key_here
```

## Run
```bash
python3 main.py
```

When prompted, enter a company name (for example: `Tesla`).

## Output
The workflow generates a Markdown report named:

```text
<CompanyName>_Competitor_Analysis.md
```

Example:

```text
Tesla_Competitor_Analysis.md
```

## Notes
- The model used by agents in `main.py` is `gpt-4o-mini`.
- Search quality depends on publicly available web content.
- The process runs sequentially: research -> analysis -> editing.