
import streamlit as st
from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

api_key = st.secrets["GEMINI_API_KEY"]
client = genai.Client(api_key=api_key)

st.set_page_config(page_title="My AI Chatbot", page_icon="🤖")
st.title("🤖 My AI Chatbot")
st.write("Ask me anything!")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

user_input = st.chat_input("Type your message...")

if user_input:
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.write(user_input)

    try:
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=[
                        f"{m['role']}: {m['content']}"
                        for m in st.session_state.messages
                    ]
                )

                ai_reply = response.text
                st.write(ai_reply)

        st.session_state.messages.append(
            {"role": "assistant", "content": ai_reply}
        )

    except Exception as e:
        st.error(f"Something went wrong: {e}")
