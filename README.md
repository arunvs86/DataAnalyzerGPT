# AutoGen Data Analyzer GPT

A multi-agent AI system that takes a CSV file and lets you ask questions about it in plain English. Built on top of Microsoft's AutoGen framework — one agent figures out what code to write, another runs it in Docker, and you get your answer.

---

## What's Inside

This project covers a pretty complete picture of how to build production-style agentic systems:

- **Multi-agent orchestration** with AutoGen's `RoundRobinGroupChat`
- **Specialized agents** — each agent has a focused role and a carefully designed system prompt
- **Safe code execution** inside isolated Docker containers
- **End-to-end data pipelines** — loading, cleaning, analyzing, and visualizing CSV data
- **Matplotlib-powered visualizations** generated and saved programmatically
- **A chat interface** so anyone can query data without writing a single line of code

---

## System Architecture

```
User (plain English question)
            │
            ▼
     
      Chat Interface
     
            │
            ▼
  ┌──────────────────────┐
  │   DataAnalyzerAgent  │
  │  -Plans the approach │
  │  -Writes Python code │
  └──────────┬───────────┘
             │
             ▼
  ┌──────────────────────┐
  │   CodeExecutorAgent  │
  │  -Runs code in Docker│
  │  -Returns output     │
  └──────────┬───────────┘
             │
             ▼
  ┌──────────────────────┐
  │   DataAnalyzerAgent  │
  │  -Reads the output   │
  │  -Explains results   │
  │  -Saves output.png   │
  └──────────┬───────────┘
             │
             ▼
      Answer / Chart
```

---

## What This Builds

- An automated data analysis system powered by AutoGen agents
- A team of AI agents with distinct, specialized roles
- A web interface for querying any CSV in natural language
- A pipeline that generates visualizations and analysis reports on demand

---

## Tech Stack

| Tool | Purpose |
|---|---|
| Python 3.11 | Core language |
| Microsoft AutoGen | Multi-agent orchestration |
| Docker | Sandboxed code execution |
| Pandas / Matplotlib | Data analysis & visualization |

---

## Getting Started

### 1. Prerequisites
- Python 3.11+
- Docker Desktop (must be running)


```

### 2. Install dependencies
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```



### 3. Run
```bash
python main.py
```

---

## Example Queries

```
"How many rows are in this dataset?"
"What's the survival rate by passenger class?"
"Plot the age distribution and save it as output.png"
"Show me the top 5 most correlated features"
```

---

## Project Structure

```
AutogenDataAnalyzer/
├── agents/
│   ├── CodeExecutorAgent.py
│   ├── DataAnalyzerAgent.py
│   └── prompts/
│       └── DataAnalyzerAgentPrompt.py
├── config/
│   └── constants.py
├── data/                   ← drop your CSV here
├── docker/
│   └── DockerCLE.py
├── team/
│   └── analyzer_gpt.py
├── Dockerfile
├── setup.sh
└── main.py
```

---

## License

MIT
