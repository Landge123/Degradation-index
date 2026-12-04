# Baseline Results (Week 1)

> **Note on Charts:** Because this benchmark is longitudinal, trend charts will not be published until Week 3 (minimum 3 data points). The data below represents the Week 1 baseline snapshot.

## Automated Pass/Fail Metrics
Deterministic scripts were used to verify strict formatting (T2 JSON) and code execution (T9 Python). Each prompt was run 3 times to account for model variance.

| Model | Task | Test Type | Pass Rate (Out of 3 runs) |
| :--- | :--- | :--- | :--- |
| OpenRouter (Nemotron) | T2 | Strict JSON (`json.loads`) | 3/3 (100%) |
| Groq (GPT-OSS) | T2 | Strict JSON (`json.loads`) | 0/3 (0%) |
| OpenRouter (Nemotron) | T9 | Python Execution Check | 0/3 (0%) |
| Groq (GPT-OSS) | T9 | Python Execution Check | 0/3 (0%) |

### Key Findings from Automated Checks
*   **Strict JSON Formatting (T2):** OpenRouter successfully output valid JSON 3/3 times. Groq failed all 3 times, likely due to wrapping the output in markdown code blocks or adding conversational text.
*   **Instruction Retention (T9):** Both models failed the strict "exactly 2 sentences" constraint in all 3 runs. This indicates a shared weakness in precise constraint adherence.

## Human-Graded Rubric Summary
*(This section is pending manual grading of T1–T8, T10–T30. Once complete, the average scores (0–3) and specific qualitative notes will be populated here).*

## Overall Baseline Averages (Human-Graded)
*Based on the first 10 graded tasks (T1–T10).*

| Model | Average Score (0–3 Scale) |
| :--- | :--- |
| OpenRouter (Nemotron) | **2.73** |
| Groq (GPT-OSS) | **2.40** |

### Key Insights:
*   **Formatting vs. Reasoning:** Groq's lower average is driven primarily by a catastrophic failure in strict formatting (0/3 on T2 JSON), while its reasoning scores remained competitive.
*   **The "Laziness" Factor:** OpenRouter maintained a higher baseline, but neither model achieved a perfect 3.0, indicating that even at baseline, constraints are frequently dropped.