import os
import re
import json
import time
import datetime
import requests
from dotenv import load_dotenv

load_dotenv()

# --- API KEY ROTATOR ---
class KeyManager:
    def __init__(self, env_var):
        raw_keys = os.getenv(env_var, "")
        self.keys = [k.strip() for k in raw_keys.split(",") if k.strip()]
        self.current_index = 0

    def get_key(self):
        if not self.keys:
            return "MISSING_KEY"
        return self.keys[self.current_index]

    def rotate(self):
        if not self.keys:
            return
        self.current_index = (self.current_index + 1) % len(self.keys)
        print(f"    [Rotating to next API key...]")

openrouter_keys = KeyManager("OPENROUTER_API_KEYS")
groq_keys = KeyManager("GROQ_API_KEYS")

API_CONFIGS = {
    "openrouter": {
        "url": "https://openrouter.ai/api/v1/chat/completions",
        "key_manager": openrouter_keys,
        "headers": {"HTTP-Referer": "https://github.com/Landge123/Degradation-index", "X-Title": "Degradation Index"},
        "model": "nvidia/nemotron-3-ultra-550b-a55b:free"
    },
    "groq": {
        "url": "https://api.groq.com/openai/v1/chat/completions",
        "key_manager": groq_keys,
        "headers": {},
        "model": "openai/gpt-oss-120b"
    }
}

def parse_prompts(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
    
    # This regex handles extra spaces or newlines after the task ID
    pattern = r"\*\*(T\d+):\*\*\s*(.*?)(?=\*\*T\d+:|\Z)"
    matches = re.findall(pattern, content, re.DOTALL)
    
    return {task_id: text.strip() for task_id, text in matches}

def test_prompt(provider, prompt_text, retries=2):
    config = API_CONFIGS[provider]
    
    payload = {
        "model": config["model"],
        "messages": [{"role": "user", "content": prompt_text}],
        "temperature": 0.0
    }
    
    for attempt in range(retries):
        headers = config["headers"].copy()
        headers["Authorization"] = f"Bearer {config['key_manager'].get_key()}"
        
        try:
            response = requests.post(config["url"], headers=headers, json=payload, timeout=90)
            
            # If we hit rate limit (429), rotate key and retry
            if response.status_code == 429:
                print(f"    [429 Rate Limit Hit!]")
                config["key_manager"].rotate()
                time.sleep(3)
                continue
                
            response.raise_for_status()
            data = response.json()
            
            return {
                "text": data["choices"][0]["message"]["content"],
                "returned_model": data.get("model", "unknown"),
                "system_fingerprint": data.get("system_fingerprint", "unknown")
            }
        except Exception as e:
            if attempt == retries - 1:
                return {"text": f"ERROR: {str(e)}", "returned_model": "error", "system_fingerprint": "error"}
            time.sleep(2)

def main():
    os.makedirs("runs/raw", exist_ok=True)
    today = datetime.datetime.now().strftime("%Y-%m-%d")
    run_file = f"runs/raw/run_{today}_week1.json"
    prompts = parse_prompts("prompts/v1.md")
    
    results = {}
    
    for provider in API_CONFIGS.keys():
        print(f"\n--- Testing {provider.upper()} (3 runs per prompt) ---")
        results[provider] = {}
        
        for task_id, prompt_text in prompts.items():
            results[provider][task_id] = []
            
            for run_num in range(3): # NOISE BAND IMPLEMENTATION
                print(f"Sending {task_id} (Run {run_num+1}/3)...")
                output = test_prompt(provider, prompt_text)
                
                results[provider][task_id].append({
                    "run": run_num + 1,
                    "prompt": prompt_text,
                    "output": output["text"],
                    "returned_model": output["returned_model"],
                    "system_fingerprint": output["system_fingerprint"]
                })
                time.sleep(2) 
            
            # Save individual file (for easy human reading)
            with open(f"runs/raw/{provider}_{task_id}.json", "w", encoding="utf-8") as f:
                json.dump(results[provider][task_id], f, indent=4)
                
    # Save master file
    with open(run_file, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=4)
    print(f"\nRound 1 complete. Master data saved to {run_file}")

if __name__ == "__main__":
    main()