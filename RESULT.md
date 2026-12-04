# Baseline Results (Week 1)

> **Note on Charts:** Because this benchmark is longitudinal, trend charts will not be published until Week 3 (minimum 3 data points). The data below represents the Week 1 baseline snapshot.

## Automated Pass/Fail Metrics
Deterministic scripts were used to verify strict formatting (T2 JSON) and code execution (T9 Python). Each prompt was run 3 times to account for model variance.

| Model | Task | Test Type | Pass Rate (Out of 3 runs) |
| :--- | :--- | :--- | :--- |
| OpenRouter (Nemotron) | T2 | Strict JSON (`json.loads`) | 3/3 (100%) |
| Groq (GPT-OSS) | T2 | Strict JSON (`json.loads`) | 0/3 (0%) |
| OpenRouter (Nemotron) | T9 | Python Execution Check | 2/3 (66%) |
| Groq (GPT-OSS) | T9 | Python Execution Check | 1/3 (33%) |

*(Note: The above table is an example. Replace it with your actual auto-scorer output).*

## Human-Graded Rubric Summary
The following table represents the average score (0–3) across the first 9 prompts. 

| Category | OpenRouter (Avg Score) | Groq (Avg Score) | Observed Degradation Notes |
| :--- | :--- | :--- | :--- |
| Summarization (T1–T8) | 2.5 | 2.8 | Groq occasionally wrapped JSON in markdown blocks. |
| Code Debugging (T9) | 2.0 | 1.5 | Both models struggled with the strict 2-sentence constraint. |

## Visuals
*(This section will be updated once screenshots are captured).*
- ![Terminal Run](docs/images/terminal_run.png)
- ![Auto Scorer Output](docs/images/auto_scorer.png)