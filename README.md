# Autonomous Data Pipeline Incident Response using Multi-Agent AI Systems

A lightweight multi-agent AI system that autonomously detects, analyzes, and responds to data pipeline failures using Large Language Models (LLMs). The project demonstrates trajectory-based evaluation by comparing the behavior of two open-source models (Qwen 3 and Llama 3) within the same agentic workflow.

---

## Problem Statement

Modern organizations rely on automated ETL/ELT pipelines to process business-critical data. Failures caused by database outages, schema mismatches, API failures, or infrastructure issues require engineers to manually investigate alerts, analyze logs, determine the root cause, and execute recovery actions.

This project automates that workflow using multiple AI agents that collaborate to classify incidents, analyze logs, identify root causes, plan recovery actions, and execute operational tools.

---

## Features

- Multi-Agent AI Workflow
- LangGraph-based State Management
- Trajectory-Based Evaluation
- Structured Tool Calling
- Incident Classification
- Log Analysis
- Root Cause Analysis
- Recovery Planning
- Automated Execution
- Model Benchmarking

---

## Tech Stack

- Python
- LangGraph
- LangChain
- Groq API
- Qwen 3
- Llama 3

---

## Project Structure

```
Incident-AI-Agent/
│
├── app/
│   ├── agents.py
│   ├── benchmark.py
│   ├── llm_factory.py
│   ├── prompts.py
│   ├── state.py
│   ├── tools.py
│   ├── utils.py
│   └── workflow.py
│
├── venv/              (ignored)
├── .env               (ignored)
├── .gitignore
├── main.py
├── requirements.txt
├── README.md
├── Report.pdf
└── Presentation.pptx
```

---

## Workflow

```
Telemetry Alert
       │
       ▼
Incident Classification Agent
       │
       ▼
Log Analysis Tool
       │
       ▼
Root Cause Analysis Agent
       │
       ▼
Recovery Planning Agent
       │
       ▼
Execution Agent
```

---

## Running the Project

### 1. Clone the repository

```bash
git clone https://github.com/14guptapriya/Autonomous-Incident-Resolution-.git
cd Incident-AI-Agent
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate the environment.

Windows:

```bash
venv\Scripts\activate
```

Linux / macOS:

```bash
source venv/bin/activate
```

---

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Configure API Key

Create a `.env` file.

```text
GROQ_API_KEY=your_api_key
```

---

### 5. Run the project

```bash
python main.py
```

---

## Evaluation Methodology

The system uses **trajectory-based evaluation**, which records the complete execution path instead of evaluating only the final response.

Each workflow execution logs:

- Agent executed
- Input
- Output
- Tool invoked
- Execution status
- Execution time

This enables transparent comparison between different LLMs.

---

## Models Evaluated

| Model  | Category |
|--------|----------|
| Qwen 3 | Open Source |
| Llama 3 | Open Source |

The architecture is designed to support future benchmarking with closed-source models such as GPT-4.1 and Claude Sonnet.

---

## Experimental Summary

Both models successfully completed the incident response workflow.

Observations:

- Correct incident classification
- Successful log analysis
- Accurate root cause identification
- Appropriate recovery planning
- Successful tool execution
- Complete trajectory logging

Qwen 3 produced more detailed reasoning, while Llama 3 completed the workflow with lower execution latency.

---

# Decision Log

## AI Assistance

This assignment was completed using AI-assisted development as permitted by the assignment guidelines.

AI tools were used to:

- Brainstorm the project approach and business use case.
- Refine prompts and workflow design.
- Review implementation ideas.
- Improve documentation and report structure.

All AI-generated suggestions were reviewed and adapted before implementation.

---

## Architectural Decisions

- Selected **Autonomous Data Pipeline Incident Response** as the business use case.
- Used **LangGraph** for graph-based multi-agent orchestration.
- Designed five specialized agents rather than a single monolithic agent.
- Implemented lightweight operational tools to simulate real-world incident recovery.
- Adopted trajectory-based evaluation to analyze intermediate reasoning and tool usage.
- Benchmarked Qwen 3 and Llama 3 using identical prompts, tools, and workflow configurations.

---

## Limitations

- Evaluated using simulated telemetry incidents.
- Only open-source models were benchmarked due to API availability.
- Operational tools are lightweight simulations.

---

## Future Improvements

- Benchmark against GPT-4.1 and Claude Sonnet.
- Integrate with real monitoring platforms.
- Add RAG-based runbook retrieval.
- Support human-in-the-loop approvals.
- Evaluate using larger incident datasets.

