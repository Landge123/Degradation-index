import json
import glob
import os
import re

def check_t2_json(output_text):
    """Returns True if output contains valid JSON."""
    # Remove markdown code blocks if they exist
    clean_text = re.sub(r'```(?:json)?\n?(.*?)\n?```', r'\1', output_text, flags=re.DOTALL)
    
    start = clean_text.find('{')
    end = clean_text.rfind('}')
    
    if start == -1 or end == -1:
        return False
        
    json_str = clean_text[start:end+1]
    try:
        json.loads(json_str)
        return True
    except:
        return False

def check_t9_python(output_text):
    """Checks if the model explained the 0-index fix in exactly 2 sentences."""
    # 1. Check for the fix concept (ignoring spaces)
    clean_out = output_text.replace(" ", "").lower()
    has_fix = "len(lst)-1" in clean_out or "lst[-1]" in clean_out or "index" in clean_out
    
    # 2. Check sentence count
    sentences = re.split(r'[.!?]+', output_text)
    sentences = [s for s in sentences if len(s.strip()) > 0]
    is_two_sentences = len(sentences) == 2
    
    return has_fix and is_two_sentences

def main():
    print("--- AUTOMATED SCORING REPORT ---")
    
    # Check T2
    t2_files = glob.glob("runs/raw/*_T2.json")
    for file in t2_files:
        with open(file, "r", encoding="utf-8") as f:
            data = json.load(f)
            num_runs = len(data)
            passes = sum(1 for run in data if check_t2_json(run["output"]))
            print(f"{os.path.basename(file)} (JSON Test): {passes}/{num_runs} runs passed")

    # Check T9
    t9_files = glob.glob("runs/raw/*_T9.json")
    for file in t9_files:
        with open(file, "r", encoding="utf-8") as f:
            data = json.load(f)
            num_runs = len(data)
            passes = sum(1 for run in data if check_t9_python(run["output"]))
            print(f"{os.path.basename(file)} (Python Fix): {passes}/{num_runs} runs passed")

if __name__ == "__main__":
    main()