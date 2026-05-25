# CrewAI Personality Test Generator

An AI-powered multi-agent system that automatically designs, validates, and generates a production-ready personality test web application — entirely from scratch using [CrewAI](https://github.com/joaomdmoura/crewAI).

## Overview

This project uses three specialized AI agents working sequentially to:

1. **Design** a psychologically sound personality test (based on Big Five, 16 Personalities, and 4 Colors frameworks)
2. **Review & validate** the test against professional standards
3. **Generate** a complete, executable Streamlit web application

The result is a fully functional Python app that end-users can run to discover their personality type.

## Project Structure

```
crewai_agent/
├── crewai_ai.py        # Entry point — builds and runs the CrewAI pipeline
├── crewhelper.py       # Agent and task factory functions
├── test.py             # Sample generated Streamlit app (personality test UI)
└── .env                # API keys (not committed to version control)
```

## How It Works

```
crewai_ai.py
│
├── 1. Test Expert Agent
│       └── Task: Design personality types, questions (12 total), and scoring algorithm
│
├── 2. Test Consultant Agent
│       └── Task: Review for errors, validate against established frameworks, suggest improvements
│
└── 3. Software Engineer Agent
        └── Task: Write a complete, single-file Streamlit app implementing the validated test
```

Tasks run **sequentially** — each agent receives the output of the previous one as context.

## Personality Type System

The generated test classifies users into one of four types:

| Type | Description |
|------|-------------|
| Düşünen (Analytical) | Logical, data-driven, systematic |
| Duygusal (Empathetic) | Emotionally intelligent, people-focused |
| Yaratan (Innovative) | Creative, idea-oriented, experimental |
| Organize (Planner) | Structured, goal-driven, detail-oriented |

Scoring: 12 questions are grouped into 4 categories (3 questions each, rated 1–5). The category with the highest score determines the personality type.

## Tech Stack

| Component | Technology |
|-----------|-----------|
| Agent framework | [CrewAI](https://github.com/joaomdmoura/crewAI) |
| Language model | OpenAI GPT-4o-mini |
| Web UI (generated app) | [Streamlit](https://streamlit.io) |
| Environment config | python-dotenv |
| Alternative LLMs | Groq, Google Generative AI |

## Prerequisites

- Python 3.10+
- An OpenAI API key

## Installation

```bash
# 1. Clone the repository
git clone <repo-url>
cd crewai_agent

# 2. Install dependencies
pip install crewai streamlit python-dotenv openai

# 3. Configure environment variables
cp .env.example .env   # then fill in your keys
```

### `.env` File

```env
openai_apikey=sk-...
GROQ_API_KEY=...           # optional
GOOGLE_API_KEY=...         # optional
TAVILY_API_KEY=...         # optional
STABILITY_API_KEY=...      # optional
CREWAI_DISABLE_PROMPT_CACHING=True
```

## Usage

### Run the generator

```bash
python crewai_ai.py
```

The pipeline will:
1. Print agent reasoning and task outputs to the console
2. Display the final generated Streamlit code with separator lines

### Run the sample Streamlit app

A pre-generated example is already included as `test.py`:

```bash
streamlit run test.py
```

Open `http://localhost:8501` in your browser to take the personality test.

## Agents

### Test Expert (`crewhelper.py → test_expert()`)
- **Role:** Kişilik Testleri Uzmanı (Personality Test Expert)
- **Responsibility:** Define personality types, write test questions, and build the scoring algorithm
- **Frameworks used:** Big Five, 16 Personalities, 4 Colors

### Test Consultant (`crewhelper.py → test_consultant()`)
- **Role:** Kişilik Testleri Danışmanı (Personality Test Consultant)
- **Responsibility:** Review the test for errors, validate professional alignment, provide actionable improvement suggestions

### Software Engineer (`crewhelper.py → software_engineer()`)
- **Role:** Yazılım Mühendisi (Software Engineer)
- **Responsibility:** Implement the final, reviewed test as a single-file Streamlit application with no external dependencies

## Configuration

The LLM is configured in `crewai_ai.py`:

```python
llm = LLM(model="openai/gpt-4o-mini", temperature=0.2)
```

- Lower `temperature` (0.0–0.3) → more consistent, structured output
- Higher `temperature` (0.7–1.0) → more creative, varied output

## Notes

- All agent instructions and generated content are in **Turkish** by default
- The software engineer agent is instructed to produce self-contained code with no external file dependencies
- The entire pipeline runs end-to-end with a single `python crewai_ai.py` command

## License

MIT
