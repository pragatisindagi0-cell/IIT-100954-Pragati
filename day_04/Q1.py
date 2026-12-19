
import requests
import os
import time
from dotenv import load_dotenv

# Load API key from .env
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Same prompt for both models
prompt = input("Enter your question: ")

# --------------------------------
# GROQ API
# --------------------------------

groq_url = "https://api.groq.com/openai/v1/chat/completions"

groq_headers = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {GROQ_API_KEY}"
}

groq_body = {
    "model": "openai/gpt-oss-20b",
    "messages": [
        {
            "role": "user",
            "content": prompt
        }
    ]
}

print("\nConnecting to Groq...")

try:
    start = time.perf_counter()

    response = requests.post(
        groq_url,
        json=groq_body,
        headers=groq_headers,
        timeout=120
    )

    response.raise_for_status()

    result = response.json()
    groq_answer = result["choices"][0]["message"]["content"]

    groq_time = time.perf_counter() - start

    print("\n------ GROQ RESPONSE ------")
    print(groq_answer)
    print("Groq Time:", round(groq_time, 3), "seconds")

except requests.exceptions.RequestException as e:
    groq_answer = None
    groq_time = None
    print("Groq Error:", e)


# --------------------------------
# OLLAMA API
# --------------------------------

ollama_url = "http://localhost:11434/api/chat"

ollama_body = {
    "model": "qwen2.5:3b",
    "messages": [
        {
            "role": "user",
            "content": prompt
        }
    ],
    "stream": False
}

print("\nConnecting to Ollama...")

try:
    start = time.perf_counter()

    response = requests.post(
        ollama_url,
        json=ollama_body,
        timeout=180
    )

    response.raise_for_status()

    result = response.json()
    ollama_answer = result["message"]["content"]

    ollama_time = time.perf_counter() - start

    print("\n------ OLLAMA RESPONSE ------")
    print(ollama_answer)
    print("Ollama Time:", round(ollama_time, 3), "seconds")

except requests.exceptions.RequestException as e:
    ollama_answer = None
    ollama_time = None
    print("Ollama Error:", e)


# --------------------------------
# COMPARISON
# --------------------------------

print("\n------ SPEED COMPARISON ------")

if groq_time is not None and ollama_time is not None:

    print("Groq:", round(groq_time, 3), "seconds")
    print("Ollama:", round(ollama_time, 3), "seconds")

    if groq_time < ollama_time:
        print("Groq is faster.")

    elif ollama_time < groq_time:
        print("Ollama is faster.")

    else:
        print("Both have equal speed.")
