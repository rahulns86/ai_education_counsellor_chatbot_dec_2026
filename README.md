# AI Education Counsellor Chatbot

A generative AI chat assistant built with **Python, Streamlit and the OpenAI API (GPT-4o-mini)**. It helps prospective students explore data science and AI learning paths, and its system prompt is designed to stop the model from making things up.

## Features

- **Multi-turn conversation memory** held in Streamlit session state
- **Guardrailed system prompt**: the model must not invent fees, placement guarantees, eligibility rules or course details, and must say when information is unavailable
- **Low temperature (0.1)** for consistent, factual answers
- **Secure key handling** through Streamlit secrets; no API keys in the code or repository
- **Quick-start prompts**, a "new chat" reset, and user-friendly error handling for API, network and quota failures
- Custom UI styling with CSS

## Tech stack

Python · Streamlit · OpenAI API (GPT-4o-mini) · Prompt engineering

## Project structure

```
ai-education-counsellor-chatbot/
├── app.py                          # Main app (guardrails, memory, UI)
├── examples/
│   └── basic_chatbot.py            # First version: minimal chat with name memory
├── .streamlit/
│   └── secrets.toml.example        # Template for your API key
├── docs/
│   └── screenshot.png              # App screenshot
├── requirements.txt
├── .gitignore
└── LICENSE
```

## Run locally

```bash
git clone https://github.com/<your-username>/ai-education-counsellor-chatbot.git
cd ai-education-counsellor-chatbot
pip install -r requirements.txt

# add your key
cp .streamlit/secrets.toml.example .streamlit/secrets.toml
# then edit .streamlit/secrets.toml and paste your OpenAI API key

streamlit run app.py
```

## Screenshot

![App screenshot](docs/screenshot.png)

## What I would add next

- Retrieval-augmented generation (RAG) over real course documents
- Prompt-injection and jailbreak test cases mapped to the OWASP Top 10 for LLM Applications
- Response logging and evaluation

## Author

**Rahul N Sagar**, Data Scientist and AI Security Consultant
[LinkedIn](https://www.linkedin.com/in/rahul-n-sagar-340032b)
