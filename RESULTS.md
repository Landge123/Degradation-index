# Baseline Results (Week 1)

> **Note:** Because this benchmark is longitudinal, trend charts will not be published until Week 3. The data below represents the Week 1 baseline snapshot.

## Automated Pass/Fail Metrics
Deterministic scripts were used to verify strict formatting (T2 JSON) and code execution (T9 Python). Each prompt was run 3 times to account for model variance.

| Model | Task | Test Type | Pass Rate |
| :--- | :--- | :--- | :--- |
| OpenRouter (Nemotron) | T2 | Strict JSON | 3/3 |
| Groq (GPT-OSS) | T2 | Strict JSON | 0/3 |
| OpenRouter (Nemotron) | T9 | Python Fix | 0/3 |
| Groq (GPT-OSS) | T9 | Python Fix | 0/3 |

*Note: Human-graded rubric scores (0-3) for the remaining 28 tasks will be added upon completion of manual grading.*
