"""First version of the chatbot: a minimal Streamlit + OpenAI chat with
simple name memory. The full app is app.py in the repository root."""

import streamlit as st
from openai import OpenAI

# API key is read from .streamlit/secrets.toml (never committed to Git)
client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])

st.title("Hello AI ChatBOT 👋")

# Initialise conversation history and simple memory in session state
if "messages" not in st.session_state:
    st.session_state["messages"] = []
if "memory" not in st.session_state:
    st.session_state["memory"] = {}

st.chat_message("assistant").write("Hi, Welcome! How can I help you today?")

# Display previous messages
for msg in st.session_state["messages"]:
    st.chat_message(msg["role"]).write(msg["content"])

user_input = st.chat_input()

if user_input:
    st.chat_message("user").write(user_input)

    if "my name is" in user_input.lower():
        idx = user_input.lower().index("my name is") + len("my name is")
        words = user_input[idx:].strip().split()
        name = words[0] if words else "there"
        st.session_state["memory"]["name"] = name
        response_text = f"Nice to meet you, how can I help you {name}?"
    else:
        name = st.session_state["memory"].get("name")
        memory_content = f"User's name is {name}." if name else ""
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{
                "role": "system",
                "content": (
                    "You are a professional Education Counsellor for a data "
                    "science institute. If someone asks your name, say you are "
                    "an AI assistant powered by GPT-4o-mini. " + memory_content
                ),
            }]
            + st.session_state["messages"]
            + [{"role": "user", "content": user_input}],
        )
        response_text = response.choices[0].message.content

    st.chat_message("assistant").write(response_text)
    st.session_state["messages"].append({"role": "user", "content": user_input})
    st.session_state["messages"].append({"role": "assistant", "content": response_text})
