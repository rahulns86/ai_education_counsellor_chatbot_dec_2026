import os

import streamlit as st
from openai import (
    OpenAI,
    APIConnectionError,
    AuthenticationError,
    NotFoundError,
    PermissionDeniedError,
    RateLimitError,
)

# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------
st.set_page_config(
    page_title="AI Education Counsellor",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --------------------------------------------------
# 2. CUSTOM CSS
# --------------------------------------------------
st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(135deg, #f6f8fc 0%, #eef3ff 100%);
    }

    [data-testid="stSidebar"] {
        background: #10213f;
    }

    [data-testid="stSidebar"] * {
        color: #ffffff;
    }

    .hero {
        padding: 30px;
        border-radius: 22px;
        background: linear-gradient(120deg, #173b70, #426fe0);
        color: white;
        margin-bottom: 24px;
        box-shadow: 0 8px 25px rgba(30, 64, 130, 0.15);
    }

    .hero h1 {
        color: white;
        font-size: 34px;
        margin-bottom: 10px;
    }

    .hero p {
        font-size: 16px;
        color: #e8efff;
        margin-bottom: 0;
    }

    .section-label {
        color: #29466f;
        font-size: 19px;
        font-weight: 700;
        margin: 16px 0;
    }

    [data-testid="stChatMessage"] {
        background: rgba(255, 255, 255, 0.88);
        border: 1px solid #e3e9f4;
        border-radius: 16px;
        padding: 14px;
        box-shadow: 0 3px 12px rgba(30, 50, 90, 0.04);
        margin-bottom: 12px;
    }

    [data-testid="stChatInput"] {
        border-radius: 16px;
    }

    div.stButton > button {
        border-radius: 12px;
        border: 1px solid #d6e1f5;
        background: white;
        color: #193a68;
        min-height: 48px;
        font-weight: 500;
        transition: all 0.2s ease;
    }

    div.stButton > button:hover {
        border-color: #4776df;
        color: #2456b8;
        background: #f0f5ff;
    }

    .footer {
        text-align: center;
        color: #73819a;
        font-size: 12px;
        padding: 24px 0 8px 0;
    }

    #MainMenu, footer {
        visibility: hidden;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# --------------------------------------------------
# 3. OPENAI CLIENT
# --------------------------------------------------


@st.cache_resource
def get_openai_client():
    # st.secrets raises if no secrets.toml exists, so fall back to the env var.
    try:
        api_key = st.secrets.get("OPENAI_API_KEY")
    except Exception:
        api_key = None
    api_key = (api_key or os.getenv("OPENAI_API_KEY", "")).strip()

    if not api_key:
        raise ValueError(
            "OPENAI_API_KEY is missing. Add it to .streamlit/secrets.toml "
            "(next to app.py) or set it as an environment variable."
        )

    return OpenAI(api_key=api_key)


# --------------------------------------------------
# 4. SYSTEM PROMPT
# --------------------------------------------------
SYSTEM_PROMPT = """
You are ChatBOT_assistant, a professional Education Counsellor
for an educational institute focused on
data science, AI, and related technology education.

Your responsibilities:
1. Understand the student's career goals and background.
2. Explain relevant learning paths in simple language.
3. Ask relevant follow-up questions when needed.
4. Be polite, professional, supportive, and concise.
5. Use bullet points and step-by-step explanations
   when they make an answer easier to understand.
6. Never invent course fees, placement guarantees,
   eligibility rules, schedules, or course details.
7. If information is unavailable, clearly say so and
   recommend confirming it with the official admissions team.
8. Do not guarantee a job, salary, or placement outcome.
9. If asked your name, say you are ChatBOT_assistant, an
   Education Counsellor.
10. Focus on helping students make informed decisions.
"""

# --------------------------------------------------
# 5. SESSION STATE
# --------------------------------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "pending_prompt" not in st.session_state:
    st.session_state.pending_prompt = None

# --------------------------------------------------
# 6. SIDEBAR
# --------------------------------------------------
with st.sidebar:
    st.markdown("## 🎓 AI Counsellor")
    st.caption("AI Education Counsellor")

    st.divider()

    st.markdown("### What I can help with")
    st.markdown("""
        - Career guidance
        - Data Science courses
        - Generative AI learning
        - Course selection
        - Learning roadmaps
        - Career transition advice
        """)

    st.divider()

    if st.button("➕ Start a New Chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.pending_prompt = None
        st.rerun()

    st.caption("Powered by OpenAI")
    st.caption("Verify course-specific details with the institute.")

# --------------------------------------------------
# 7. MAIN HEADER
# --------------------------------------------------
st.markdown(
    """
    <div class="hero">
        <h1>🎓 Your AI Education Counsellor</h1>
        <p>
            Explore career opportunities, discover learning paths,
            and get guidance for your next step in technology.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# --------------------------------------------------
# 8. WELCOME SCREEN AND QUICK QUESTIONS
# --------------------------------------------------
if not st.session_state.messages:
    st.markdown("### 👋 Hello! How can I help you today?")
    st.write(
        "Ask me about your career goals, Data Science, "
        "Generative AI, or choosing a learning path."
    )

    st.markdown(
        '<div class="section-label">Try asking me</div>',
        unsafe_allow_html=True,
    )

    col1, col2 = st.columns(2)

    with col1:
        if st.button(
            "🤖 What is Generative AI?",
            use_container_width=True,
        ):
            st.session_state.pending_prompt = (
                "What is Generative AI, and how can I start learning it?"
            )
            st.rerun()

        if st.button(
            "📊 How do I start Data Science?",
            use_container_width=True,
        ):
            st.session_state.pending_prompt = (
                "How can a beginner start learning Data Science?"
            )
            st.rerun()

    with col2:
        if st.button(
            "🧭 Help me choose a career path",
            use_container_width=True,
        ):
            st.session_state.pending_prompt = (
                "Help me choose a technology career path based on "
                "my education, experience, and goals."
            )
            st.rerun()

        if st.button(
            "💼 How do I switch to AI?",
            use_container_width=True,
        ):
            st.session_state.pending_prompt = (
                "Give me a step-by-step roadmap to transition " "into an AI career."
            )
            st.rerun()

# --------------------------------------------------
# 9. DISPLAY CHAT HISTORY
# --------------------------------------------------
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# --------------------------------------------------
# 10. CHAT INPUT AND AI RESPONSE
# --------------------------------------------------
typed_prompt = st.chat_input("Ask your education or career question...")

user_input = st.session_state.pending_prompt or typed_prompt
st.session_state.pending_prompt = None

if user_input:
    # Save and display the user's message exactly once.
    st.session_state.messages.append({"role": "user", "content": user_input})

    with st.chat_message("user"):
        st.markdown(user_input)

    try:
        client = get_openai_client()

        with st.chat_message("assistant"):
            with st.spinner("AI_Bot is preparing your answer..."):
                response = client.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=[
                        {
                            "role": "system",
                            "content": SYSTEM_PROMPT,
                        },
                        *st.session_state.messages,
                    ],
                    temperature=0.1,
                )

                answer = response.choices[0].message.content

                if not answer:
                    answer = (
                        "Sorry, I couldn't generate a response. "
                        "Please try asking again."
                    )

                st.markdown(answer)

        # Save the assistant response exactly once.
        st.session_state.messages.append({"role": "assistant", "content": answer})

    except ValueError as exc:  # missing key
        st.error(str(exc))
    except AuthenticationError:
        st.error("Invalid API key (401). Check OPENAI_API_KEY in secrets.toml.")
        get_openai_client.clear()  # so a corrected key is picked up
    except RateLimitError as exc:
        st.error(f"Rate limit or quota exceeded (429). Check billing/credits.\n\n{exc}")
    except (NotFoundError, PermissionDeniedError) as exc:
        st.error(f"Your key can't use this model.\n\n{exc}")
    except APIConnectionError as exc:
        st.error(f"Couldn't reach the OpenAI API (network/proxy/VPN).\n\n{exc}")
    except Exception as exc:
        st.error("Sorry, I couldn't process your request.")
        st.exception(exc)  # shows the real error and traceback

st.markdown(
    """
    <div class="footer">
        AI Education Counsellor · AI-generated responses may
        contain errors. Confirm important course details
        with the official team.
    </div>
    """,
    unsafe_allow_html=True,
)
