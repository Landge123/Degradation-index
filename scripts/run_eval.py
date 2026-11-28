import os
import re
import json
import time
import datetime
import requests
from dotenv import load_dotenv

load_dotenv()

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
        "model": "openai/gpt-oss-120b"
    }
}

def parse_prompts(file_path):
    """Parses the markdown file to extract task IDs and prompts."""
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
    
    # Regex to find T1, T2, etc., and grab everything until the next T#
    pattern = r"\*\*(T\d+):\*\* (.*?)(?=\*\*T\d+:|\Z)"
    matches = re.findall(pattern, content, re.DOTALL)
    
    prompts = {}
    for task_id, text in matches:
        prompts[task_id] = text.strip()
    return prompts

def test_prompt(provider, prompt_text):
    """Sends a single prompt to the specified provider and returns the output."""
    config = API_CONFIGS[provider]
    
    payload = {
        "model": config["model"],
        "messages": [{"role": "user", "content": prompt_text}],
        "temperature": 0.0
    }
    
    try:
        response = requests.post(config["url"], headers=config["headers"], json=payload, timeout=90)
        response.raise_for_status()
        data = response.json()
        return data["choices"][0]["message"]["content"]
    except Exception as e:
        return f"ERROR: {str(e)}"

def main():
    os.makedirs("runs/raw", exist_ok=True)
    
    # Get today's date for the filename
    today = datetime.datetime.now().strftime("%Y-%m-%d")
    run_file = f"runs/raw/run_{today}.json"
    
    # Load prompts
    prompts = parse_prompts("prompts/v1.md")
    print(f"Loaded {len(prompts)} prompts.")
    
    results = {}
    
    for provider in API_CONFIGS.keys():
        print(f"\n--- Testing {provider.upper()} ---")
        results[provider] = {}
        
        for task_id, prompt_text in prompts.items():
            print(f"Sending {task_id}...")
            output = test_prompt(provider, prompt_text)
            
            results[provider][task_id] = {
                "prompt": prompt_text,
                "output": output
            }
            
            # Save raw output to individual files for easy reading
            with open(f"runs/raw/{provider}_{task_id}.json", "w", encoding="utf-8") as f:
                json.dump(results[provider][task_id], f, indent=4)
                
            print(f"  Done. Snippet: {output[:50]}...")
            time.sleep(2) # Be polite to the APIs

    # Save everything into one master file for the run
    with open(run_file, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=4)
        
    print(f"\nRound 1 complete. Data saved to {run_file}")

if __name__ == "__main__":
    main()