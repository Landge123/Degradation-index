import os
import requests
from dotenv import load_dotenv

# Load the .env file
load_dotenv()

def test_provider(name, url, key_env, model, headers_extra=None):
    print(f"\n--- Testing {name.upper()} ---")
    key = os.getenv(key_env)
    
    if not key:
        print(f"Error: {key_env} not found in .env")
        return

    print(f"Using key starting with: {key[:10]}...")
    
    headers = {"Authorization": f"Bearer {key}"}
    if headers_extra:
        headers.update(headers_extra)

    payload = {
        "model": model,
        "messages": [{"role": "user", "content": "Hello"}]
    }

    try:
        r = requests.post(url, headers=headers, json=payload, timeout=30)
        print(f"Status Code: {r.status_code}")
        print(f"Response: {r.text[:150]}...")
    except Exception as e:
        print(f"Connection Error: {e}")

# 1. Test OpenRouter
test_provider(
    name="OpenRouter",
    url="https://openrouter.ai/api/v1/chat/completions",
    key_env="OPENROUTER_API_KEYS",
    model="nvidia/nemotron-3-ultra-550b-a55b:free",
    headers_extra={"HTTP-Referer": "https://github.com/Landge123/Degradation-index"}
)

# 2. Test Groq
test_provider(
    name="Groq",
    url="https://api.groq.com/openai/v1/chat/completions",
    key_env="GROQ_API_KEYS",
    model="openai/gpt-oss-120b"
)