import csv
import os

def calculate_results():
    # Get the absolute path to the project root
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(script_dir)
    csv_path = os.path.join(project_root, "runs", "scores_v1.csv")
    
    if not os.path.exists(csv_path):
        print(f"Error: Could not find {csv_path}")
        return

    results = {}
    
    with open(csv_path, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            model = row["model"]
            task = row["task_id"]
            
            if model not in results:
                results[model] = {"total_score": 0, "count": 0, "tasks": 0}
            
            try:
                run1 = int(row["score_run1"])
                run2 = int(row["score_run2"])
                run3 = int(row["score_run3"])
                avg_score = (run1 + run2 + run3) / 3.0
                
                results[model]["total_score"] += avg_score
                results[model]["count"] += 1
                results[model]["tasks"] += 1
            except ValueError:
                pass # Skip rows with 'X'

    print("--- FINAL BASELINE AVERAGES (0-3 Scale) ---")
    for model, data in results.items():
        if data["count"] > 0:
            final_avg = data["total_score"] / data["count"]
            print(f"{model.upper()}: {final_avg:.2f} average across {data['tasks']} graded tasks.")

if __name__ == "__main__":
    calculate_results()