import streamlit as st
import openai
import base64
import requests

# -----------------------------
# 🔑 Hardcode your API key here
# -----------------------------
openai.api_key = "sk-your-api-key-here"   # <-- replace with your real key

# Model (must support text + images for image Q&A)
MODEL = "gpt-4o-mini"

st.title("🤖 Chatbot AI")

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Image upload
uploaded = st.file_uploader("Upload an image (optional)", type=["png", "jpg", "jpeg"])

# User text input
user_msg = st.text_input("Ask something:")

if st.button("Send"):
    if not user_msg and not uploaded:
        st.warning("Please type a message or upload an image.")
    else:
        with st.spinner("Thinking..."):
            try:
                if uploaded:
                    # Convert image to base64 data URL
                    b64 = base64.b64encode(uploaded.read()).decode("utf-8")
                    data_url = f"data:image/png;base64,{b64}"

                    payload = {
                        "model": MODEL,
                        "messages": [
                            {"role": "system", "content": "You are a helpful chatbot AI."},
                            {"role": "user", "content": [
                                {"type": "input_text", "text": user_msg or "Describe this image."},
                                {"type": "input_image", "image_url": data_url}
                            ]}
                        ]
                    }

                    headers = {"Authorization": f"Bearer {openai.api_key}", "Content-Type": "application/json"}
                    resp = requests.post("https://api.openai.com/v1/chat/completions", headers=headers, json=payload)
                    resp.raise_for_status()
                    answer = resp.json()["choices"][0]["message"]["content"]

                else:
                    # Text only
                    response = openai.ChatCompletion.create(
                        model=MODEL,
                        messages=[
                            {"role": "system", "content": "You are a helpful chatbot AI."},
                            {"role": "user", "content": user_msg}
                        ]
                    )
                    answer = response["choices"][0]["message"]["content"]

                st.session_state.messages.append({"user": user_msg, "bot": answer})

            except Exception as e:
                st.error(f"Error: {e}")

# Show chat history
for chat in st.session_state.messages:
    st.markdown(f"**You:** {chat['user']}")
    st.markdown(f"**Chatbot:** {chat['bot']}")
from openai import OpenAI

client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])

response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": user_input},
    ]
)

st.write(response.choices[0].message.content)
