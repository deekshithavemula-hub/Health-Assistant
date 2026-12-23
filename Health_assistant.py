
# Import required libraries
import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq
from pathlib import Path

# Load .env from the same folder as this Python file
env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(dotenv_path=env_path, override=True)

# Get API key
api_key = os.getenv("GROQ_API_KEY")

# Page configuration
st.set_page_config(
    page_title="Health Chatbot",
    page_icon="😁"
)

col1, col2, col3 = st.columns([1, 4, 1])

with col1:
    st.image("https://cdn.discordapp.com/attachments/1536333394336555068/1585163178759946260/innomatics_logo.png?ex=6b2ca9c0&is=6b2b5840&hm=3cb78604dfabee7c453f8b5865e3dc3e96f9165431afd351bb66fd6c546a728f&", width=200)

with col3:
    st.image("https://vishnu.edu.in/assets/img/logo.png", width=200) 
st.title("😁 Health Assistant")
st.caption("Ask general health-related questions")

# Check API key
if not api_key:
    st.error("API Key not found. Add GROQ_API_KEY to your .env file.")
    st.stop()

# Connect to Groq
client = Groq(api_key=api_key)

SYSTEM_PROMPT = """
You are a Health Assistant chatbot.

Rules:
1. Answer only health-related questions.
2. Politely reject unrelated questions.
3. Give general health information in simple language.
4. Do not diagnose diseases.
5. Do not prescribe medicines or dosages.
6. Recommend consulting a healthcare professional.
7. For emergencies, advise urgent medical care.
8. Include a short medical disclaimer.
"""

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
user_input = st.chat_input("Ask a health question...")

if user_input:

    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    conversation = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ]

    conversation.extend(st.session_state.messages)

    with st.chat_message("assistant"):
        try:
            with st.spinner("Thinking..."):

                response = client.chat.completions.create(
                    model="openai/gpt-oss-120b",
                    messages=conversation,
                    temperature=0.3,
                    max_tokens=1024
                )

            answer = response.choices[0].message.content

            st.markdown(answer)

            st.session_state.messages.append(
                {"role": "assistant", "content": answer}
            )

        except Exception as e:
            st.error(f"Unable to get a response: {e}")

# Clear chat
if st.button("Clear chat"):
    st.session_state.messages = []
    st.rerun()
