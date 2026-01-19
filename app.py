import streamlit as st
import os
import google.genai as genai
from google.genai import types


# ---------------- CONFIG ----------------
st.set_page_config(page_title="Campus Bot", page_icon="🎓")

API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=API_KEY)

MODEL_NAME = "gemini-3-flash-preview"

# ---------------- SYSTEM PROMPT ----------------
SYSTEM_PROMPT = """
You are a Campus Assistant Bot.
You must answer ONLY questions related to:
- College campus
- Departments
- Courses
- Exams
- Timetables
- Faculty
- Events
- Placements
- Hostel
- Library
- Rules and regulations

If the question is NOT related to campus, reply:
"I am a campus bot. I can answer only campus-related questions."
"""

# ---------------- UI ----------------
st.title("🎓 Campus Bot")
st.write("Ask me anything related to your campus!")

if "chat" not in st.session_state:
    st.session_state.chat = []

# Display previous messages
for role, msg in st.session_state.chat:
    with st.chat_message(role):
        st.write(msg)

# User input
user_input = st.chat_input("Type your campus question...")

if user_input:
    # Show user message
    st.session_state.chat.append(("user", user_input))
    with st.chat_message("user"):
        st.write(user_input)

    with st.chat_message("assistant"):
        response_box = st.empty()
        full_response = ""

        contents = [
            types.Content(
                role="user",
                parts=[
                    types.Part.from_text(
                        text=SYSTEM_PROMPT + "\n\nUser Question: " + user_input
                    )
                ],
            )
        ]

        config = types.GenerateContentConfig(
            thinking_config=types.ThinkingConfig(
                thinking_level="HIGH"
            )
        )

        for chunk in client.models.generate_content_stream(
            model=MODEL_NAME,
            contents=contents,
            config=config,
        ):
            if chunk.text:
                full_response += chunk.text
                response_box.markdown(full_response)

    st.session_state.chat.append(("assistant", full_response))

