# 🎓 AI Education Counsellor Chatbot

A generative AI chat assistant that helps prospective students explore **data science, AI and technology learning paths**. Built with **Python, Streamlit and the OpenAI API (GPT-4o-mini)**, with a guardrailed system prompt that keeps the model from inventing course fees, placement guarantees or other facts it does not have.

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.36%2B-FF4B4B?logo=streamlit&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4o--mini-412991?logo=openai&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 📌 Table of contents

1. [Overview](#-overview)
2. [Features](#-features)
3. [How it works](#-how-it-works)
4. [Guardrails and responsible AI design](#-guardrails-and-responsible-ai-design)
5. [Tech stack](#-tech-stack)
6. [Project structure](#-project-structure)
7. [Getting started](#-getting-started)
8. [Configuration](#-configuration)
9. [Usage](#-usage)
10. [Error handling](#-error-handling)
11. [Deploying to Streamlit Community Cloud](#-deploying-to-streamlit-community-cloud)
12. [Security notes](#-security-notes)
13. [Limitations](#-limitations)
14. [Roadmap](#-roadmap)
15. [License](#-license)
16. [Author](#-author)

---

## 🧭 Overview

Students who are considering a career in data science or AI often have the same questions: *Where do I start? Which path suits my background? How do I switch careers?* This app answers those questions in a friendly chat interface.

The assistant, **ChatBOT_assistant**, acts as a professional education counsellor. It:

- understands the student's goals and background,
- explains learning paths in simple language,
- asks follow-up questions when it needs more context, and
- refers students to the official admissions team when it does not have verified information.

The main design goal is **trustworthiness**: an education chatbot that invents fees or promises jobs does real harm, so the prompt and settings are tuned for safe, factual and consistent answers.

---

## ✨ Features

| Feature | Description |
|---|---|
| 💬 **Multi-turn conversation memory** | The full chat history is kept in Streamlit `session_state` and sent with each request, so the assistant remembers earlier context. |
| 🛡️ **Guardrailed system prompt** | Rules stop the model from inventing fees, placement guarantees, eligibility rules, schedules or course details. |
| 🎯 **Low temperature (0.1)** | Consistent, focused and factual answers rather than creative ones. |
| 🔐 **Secure key handling** | The API key is read from Streamlit secrets or an environment variable. No keys are written in the code or committed to the repository. |
| ⚡ **Quick-start prompts** | One-click questions such as *"What is Generative AI?"* and *"How do I switch to AI?"* for first-time users. |
| ➕ **New chat reset** | A sidebar button clears the conversation and starts fresh. |
| 🚨 **Clear error messages** | Separate, readable messages for a missing key, an invalid key, quota limits, model access and network problems. |
| 🎨 **Custom UI** | Gradient hero banner, styled chat bubbles, dark sidebar and hover effects, all done with custom CSS. |

---

## ⚙️ How it works

```mermaid
flowchart LR
    A[Student types a question<br/>or clicks a quick prompt] --> B[Streamlit app]
    B --> C[Append message to<br/>session_state history]
    C --> D[Build request:<br/>system prompt + full history]
    D --> E[OpenAI Chat Completions API<br/>gpt-4o-mini, temperature 0.1]
    E --> F[Answer shown in chat]
    F --> G[Answer saved to history]
    G --> B
```

1. **Input.** The user types a question or clicks a quick-start button. Button clicks are stored as a `pending_prompt` and processed after a rerun, so typed and clicked questions follow the same path.
2. **Memory.** Each user message is appended to `st.session_state.messages` exactly once.
3. **Request.** The app sends the **system prompt** followed by the **whole conversation** to the OpenAI Chat Completions API.
4. **Response.** The answer is displayed with a loading spinner, then saved to the history so the next turn has full context.
5. **Client caching.** The OpenAI client is created once and cached with `@st.cache_resource`. If the key turns out to be invalid, the cache is cleared so a corrected key is picked up without restarting the app.

---

## 🛡️ Guardrails and responsible AI design

The system prompt defines the assistant's role and sets clear limits on what it may say:

- ❌ **Never invent** course fees, placement guarantees, eligibility rules, schedules or course details.
- ❌ **Never guarantee** a job, salary or placement outcome.
- ✅ **Say clearly when information is unavailable** and recommend confirming with the official admissions team.
- ✅ Be polite, professional, supportive and concise.
- ✅ Use bullet points and step-by-step explanations where they help.
- ✅ Keep a fixed identity: *ChatBOT_assistant, an Education Counsellor*.

On top of the prompt:

- **Temperature 0.1** reduces random, creative output.
- The **UI footer and sidebar** remind users that AI answers may contain errors and that course details should be checked with the institute.

---

## 🧰 Tech stack

| Layer | Technology |
|---|---|
| Language | Python 3.9+ |
| Web UI | [Streamlit](https://streamlit.io/) (≥ 1.36) |
| LLM | OpenAI API: `gpt-4o-mini` via the official `openai` Python SDK (≥ 1.30) |
| Techniques | Prompt engineering, system-prompt guardrails, conversation memory |
| Styling | Custom CSS injected through `st.markdown` |

---

## 📁 Project structure

```
ai-education-counsellor-chatbot/
├── app.py                          # Main app: UI, guardrails, memory, API calls
├── examples/
│   └── basic_chatbot.py            # First version: minimal chat with name memory
├── .streamlit/
│   └── secrets.toml.example        # Template for your API key (copy to secrets.toml)
├── docs/
│   └── screenshot.png              # App screenshot used in this README
├── requirements.txt                # Python dependencies
├── .gitignore                      # Keeps secrets and build files out of Git
├── .gitattributes                  # Line-ending normalisation
└── LICENSE                         # MIT License
```

---

## 🚀 Getting started

### Prerequisites

- Python **3.9 or newer**
- An **OpenAI API key** with billing or credits enabled ([get one here](https://platform.openai.com/api-keys))
- Git

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/ai-education-counsellor-chatbot.git
cd ai-education-counsellor-chatbot
```

### 2. Create a virtual environment (recommended)

**Windows (PowerShell / Anaconda Prompt)**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux**
```bash
python3 -m venv venv
source venv/bin/activate
```

You can also use a Conda environment:
```bash
conda create -n edu-chatbot python=3.11 -y
conda activate edu-chatbot
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Add your API key

See [Configuration](#-configuration) below.

### 5. Run the app

```bash
streamlit run app.py
```

The app opens in your browser at **http://localhost:8501**.

---

## 🔑 Configuration

The app looks for `OPENAI_API_KEY` in two places, in this order:

### Option A: Streamlit secrets (recommended)

Copy the template and add your key:

**Windows**
```bash
copy .streamlit\secrets.toml.example .streamlit\secrets.toml
```

**macOS / Linux**
```bash
cp .streamlit/secrets.toml.example .streamlit/secrets.toml
```

Then edit `.streamlit/secrets.toml`:
```toml
OPENAI_API_KEY = "your-openai-api-key-here"
```

### Option B: Environment variable

**Windows (PowerShell, current session)**
```powershell
$env:OPENAI_API_KEY = "your-openai-api-key-here"
```

**macOS / Linux**
```bash
export OPENAI_API_KEY="your-openai-api-key-here"
```

> ℹ️ The app does **not** read a `.env` file automatically. If you keep your key in `.env`, either set it as an environment variable as shown above or use Option A.

### Changing the model or behaviour

These settings are in `app.py`:

| Setting | Location | Default |
|---|---|---|
| Model | `client.chat.completions.create(model=...)` | `gpt-4o-mini` |
| Temperature | `temperature=...` | `0.1` |
| Assistant rules and persona | `SYSTEM_PROMPT` | Education counsellor with guardrails |

---

## 💡 Usage

1. Open the app. A welcome screen shows four **quick-start questions**:
   - 🤖 *What is Generative AI?*
   - 📊 *How do I start Data Science?*
   - 🧭 *Help me choose a career path*
   - 💼 *How do I switch to AI?*
2. Click one, or type your own question in the chat box at the bottom.
3. Continue the conversation. The assistant remembers everything said in the current session.
4. Click **➕ Start a New Chat** in the sidebar to clear the history.

**Example questions**

- *"I have a mechanical engineering degree. Can I move into data science?"*
- *"What should I learn first: Python, SQL or statistics?"*
- *"Give me a 6-month roadmap to become a GenAI engineer."*
- *"What is the fee for your data science course?"* → the assistant explains that it does not have verified fee information and refers you to the admissions team.

### Screenshot

![App screenshot](docs/screenshot.png)

---

## 🚨 Error handling

The app catches common API problems and shows a clear message instead of crashing:

| Situation | What the user sees |
|---|---|
| No API key found | *"OPENAI_API_KEY is missing…"* with setup instructions |
| Invalid key (401) | *"Invalid API key (401)…"*. The cached client is cleared so a fixed key works straight away. |
| Quota or rate limit (429) | *"Rate limit or quota exceeded (429). Check billing/credits."* |
| Model not available to this key | *"Your key can't use this model."* |
| Network, proxy or VPN problem | *"Couldn't reach the OpenAI API…"* |
| Anything else | A general error message plus the full traceback for debugging |

---

## ☁️ Deploying to Streamlit Community Cloud

1. Push this repository to GitHub. Make sure `secrets.toml` and `.env` are **not** committed.
2. Go to [share.streamlit.io](https://share.streamlit.io/) and sign in with GitHub.
3. Click **New app**, then select this repository, the `main` branch and `app.py`.
4. Open **Advanced settings → Secrets** and paste:
   ```toml
   OPENAI_API_KEY = "your-openai-api-key-here"
   ```
5. Click **Deploy**. You get a public URL to share on your CV or LinkedIn.

---

## 🔐 Security notes

- **Never commit API keys.** The `.gitignore` already excludes `.streamlit/secrets.toml`, `.env`, `keys/` and `*.key`.
- Before pushing, check that no keys are staged:
  ```bash
  git status
  git grep -n "sk-" -- . ":(exclude)README.md"
  ```
- If a key is ever exposed, in a commit, a screenshot or a shared file, **revoke it immediately** in the [OpenAI dashboard](https://platform.openai.com/api-keys) and create a new one. Deleting the file afterwards is not enough, because Git keeps the full history.
- Set a **monthly usage limit** on your OpenAI account to protect against unexpected costs, especially for public deployments.

---

## ⚠️ Limitations

- The assistant has **no access to real course data**. It gives general guidance only and cannot quote real fees, dates or eligibility rules. This is intentional.
- Conversation memory lasts **only for the current browser session**. Refreshing the page or starting a new chat clears it.
- The full history is sent on every turn, so very long conversations use more tokens.
- Like any LLM application, answers can still contain mistakes. Users should verify important details.

---

## 🗺️ Roadmap

- [ ] **Retrieval-augmented generation (RAG)** over real course documents, so the assistant can answer course-specific questions from verified sources
- [ ] **Prompt-injection and jailbreak test suite** mapped to the OWASP Top 10 for LLM Applications
- [ ] **Response logging and evaluation** to measure answer quality and guardrail compliance
- [ ] Streaming responses for faster perceived replies
- [ ] Conversation summarisation to cut token use in long chats

---

## 📄 License

This project is licensed under the **MIT License**. See [LICENSE](LICENSE) for details.

---

## 👤 Author

**Rahul N Sagar**, Data Scientist and AI Security Consultant

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Rahul%20N%20Sagar-0A66C2?logo=linkedin&logoColor=white)](https://www.linkedin.com/in/rahul-n-sagar-340032b)

If you find this project useful, please give it a ⭐ on GitHub.
