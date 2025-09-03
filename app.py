import os
import streamlit as st
from openai import OpenAI

# Initialize OpenAI client
client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])

# Streamlit app
st.set_page_config(page_title="Chatbot AI", page_icon="🤖")
st.title("🤖 Chatbot AI")

# Store conversation in session state
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": "You are a helpful assistant."}
    ]

# Display previous messages
for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.chat_message("user").markdown(msg["content"])
    elif msg["role"] == "assistant":
        st.chat_message("assistant").markdown(msg["content"])

# Input box for new message
if user_input := st.chat_input("Type your message..."):
    # Add user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    st.chat_message("user").markdown(user_input)

    # Get response from OpenAI
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=st.session_state.messages
        )
        assistant_reply = response.choices[0].message.content

        # Add assistant response
        st.session_state.messages.append(
            {"role": "assistant", "content": assistant_reply}
        )
        st.chat_message("assistant").markdown(assistant_reply)

    except Exception as e:
        st.error(f"⚠️ Error: {e}")
