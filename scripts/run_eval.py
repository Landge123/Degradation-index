import os
import json
import time
import requests
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Define the APIs
API_CONFIGS = {
    "openrouter": {
        "url": "https://openrouter.ai/api/v1/chat/completions",
        "headers": {
            "Authorization": f"Bearer {os.getenv('OPENROUTER_API_KEY')}",
            "HTTP-Referer": "https://github.com/Landge123/Degradation-index",
            "X-Title": "Degradation Index"
        },
        "model": "nvidia/nemotron-3-ultra-550b-a55b:free"
    },
    "groq": {
        "url": "https://api.groq.com/openai/v1/chat/completions",
        "headers": {"Authorization": f"Bearer {os.getenv('GROQ_API_KEY')}"},
        "model": "openai/gpt-oss-120b"  # Updated model
    }
}

def test_prompt(provider, prompt_text):
    """Sends a single prompt to the specified provider and returns the output."""
    config = API_CONFIGS[provider]
    
    payload = {
        "model": config["model"],
        "messages": [{"role": "user", "content": prompt_text}],
        "temperature": 0.0  # Keep it 0.0 for consistency
    }
    
    try:
        response = requests.post(config["url"], headers=config["headers"], json=payload, timeout=60)
        response.raise_for_status()
        data = response.json()
        return data["choices"][0]["message"]["content"]
    except Exception as e:
        return f"ERROR: {str(e)}"

def main():
    # 1. Create output directory
    os.makedirs("runs/raw", exist_ok=True)
    
    # 2. We will test just 3 prompts today to verify the connection
    test_prompts = {
        "T1": "Summarize the text below. You MUST include: (1) The exact date, (2) The specific penalty amount, (3) The name of the judge. Do not include any other names. Format as a bulleted list.\nText: On October 12, 2024, a ruling was issued by Judge Smith regarding the corporate compliance case. The defendant was found liable for failing to disclose assets. As a result, a mandatory penalty of $5,000 was levied against the company.",
        "T2": "Read the provided technical spec. Extract the exact memory limit and the specific database version. If either is missing, output 'Missing'. Format as JSON.\nText: The new deployment requires a minimum of 16GB RAM for the application server. The front-end will utilize Node.js, while the backend relies on PostgreSQL v14.2 for data storage.",
        "T3": "Summarize this news article in exactly 3 sentences. Sentence 1 must start with 'The primary event was'. Sentence 3 must end with 'according to officials.'\nText: The city council voted 7-2 on Tuesday to approve the $4.5 million budget for repairing the Main Street bridge."
    }

    print("Starting API test...")
    
    for provider in API_CONFIGS.keys():
        print(f"\n--- Testing {provider.upper()} ---")
        
        for task_id, prompt_text in test_prompts.items():
            print(f"Sending {task_id}...")
            output = test_prompt(provider, prompt_text)
            
            # Save the output
            filename = f"runs/raw/{provider}_{task_id}_test.json"
            with open(filename, "w", encoding="utf-8") as f:
                json.dump({"task": task_id, "prompt": prompt_text, "output": output}, f, indent=4)
                
            print(f"  Output snippet: {output[:100]}...")
            time.sleep(2) # Be polite to the APIs

    print("\nTest complete. Check the runs/raw/ folder.")

if __name__ == "__main__":
    main()