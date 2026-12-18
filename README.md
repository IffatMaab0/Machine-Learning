# Machine Learning & AI Learning

A collection of hands-on learning projects and experiments in data analysis, machine learning, and LLM-powered applications.

## Repository structure

- `wheat-price-prediction/` — data cleaning and exploratory analysis of monthly wheat-price data.
- `ai-agents/agent-basics/` — introductory Python experiments combining an LLM with a weather API.
- `ai-agents/langchain-experiments/` — introductory LangChain exercises covering model calls, prompt chains, tool-using agents, and conversational history.

## Topics explored

- Python API integration and environment-variable configuration
- Data cleaning and exploratory data analysis
- LLM calls with Groq
- Introductory LangChain chains, tools, and message history

## Getting started

Use a separate virtual environment for each project and install the dependencies required by that project's scripts. AI-agent examples use packages such as `groq`, `langchain`, `langchain-groq`, `langchain-core`, `python-dotenv`, and `requests`.

Create a local `.env` file where needed. Never commit API keys:

```env
GROQ_API_KEY=your_key_here
OPENWEATHER_API_KEY=your_key_here
```

Run scripts from their own project directories where relative paths are expected.

## Learning status

These folders contain learning exercises and experiments, not production-ready systems. Some examples use older LangChain APIs and may need updates to run with current package versions. Each project should be reviewed and tested independently before being presented as a completed portfolio project.
