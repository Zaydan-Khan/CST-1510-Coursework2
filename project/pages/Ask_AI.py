import streamlit as st
from app_model.ai import get_ai_response
from app_model.session import require_login

st.set_page_config(page_title="Ask AI", layout="wide")

require_login()

st.title("C-WORLD AI Assistant")
st.write("Ask questions about cetaceans, marine mammals, wildlife observations and biology.")

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "system",
            "content": """
            You are the C-WORLD marine biology assistant.
            Help users understand cetaceans, marine mammals,
            wildlife observations, conservation and biology.
            Give clear, accurate and educational answers.
            """
        }
    ]

# Display previous messages
for message in st.session_state.messages:
    if message["role"] != "system":
        with st.chat_message(message["role"]):
            st.write(message["content"])

# Chat input
prompt = st.chat_input("Ask C-WORLD AI something...")

if prompt:

    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.write(prompt)

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):
            try:
                answer = get_ai_response(st.session_state.messages)
                st.write(answer)

                st.session_state.messages.append(
                    {"role": "assistant", "content": answer}
                )

            except Exception as e:
                st.error(f"Something went wrong: {e}")
