
import streamlit as st
import requests
import os
from dotenv import load_dotenv

load_dotenv()

st.title("AI Chat Application")
st.write("Connect with Groq and Ollama")

# Sidebar
st.sidebar.title("Select AI Model")

model_choice = st.sidebar.selectbox(
    "Choose Model",
    ["Groq", "Ollama"]
)

# User input
question = st.text_input("Enter your question")

if st.button("Generate Answer"):

    if question:

        with st.spinner("Generating response..."):

            try:

                if model_choice == "Groq":

                    url = "https://api.groq.com/openai/v1/chat/completions"

                    headers = {
                        "Authorization": f"Bearer {os.getenv('GROQ_API_KEY')}",
                        "Content-Type": "application/json"
                    }

                    data = {
                        "model": "openai/gpt-oss-20b",
                        "messages": [
                            {
                                "role": "user",
                                "content": question
                            }
                        ]
                    }

                    response = requests.post(
                        url,
                        headers=headers,
                        json=data,
                        timeout=120
                    )

                    response.raise_for_status()

                    answer = response.json()["choices"][0]["message"]["content"]

                else:

                    url = "http://localhost:11434/api/chat"

                    data = {
                        "model": "qwen2.5:3b",
                        "messages": [
                            {
                                "role": "user",
                                "content": question
                            }
                        ],
                        "stream": False
                    }

                    response = requests.post(
                        url,
                        json=data,
                        timeout=180
                    )

                    response.raise_for_status()

                    answer = response.json()["message"]["content"]

                st.subheader("AI Response")
                st.write(answer)

            except requests.exceptions.RequestException as e:
                st.error(f"API Error: {e}")

    else:
        st.warning("Please enter a question.")
