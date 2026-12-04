# The Degradation Index: Project Overview

## 1. Project Summary
**The Degradation Index** is a longitudinal reliability benchmark for mainstream AI assistants. 

Unlike traditional academic benchmarks (like MMLU or GSM8K) that measure a model's maximum capability ceiling at a single point in time, this project measures **stability in everyday use**. It answers the question: *"Do AI models get 'lazier,' forget instructions, or degrade in formatting over time?"*

The project runs a fixed set of real-world prompts against fixed models on a weekly basis, measuring the delta (degradation) week-over-week.

## 2. The Problem
Users frequently report that AI assistants get "lazier" over time—ignoring constraints, refusing to format JSON correctly, or providing templated, low-effort answers. 
However:
*   **Vendors** have no incentive to publish data on their own model degradation.
*   **Academic benchmarks** measure capability ceilings, not stability. A model can score 90% on a math test but still fail to follow a simple formatting instruction on a Tuesday afternoon.
*   **No one is measuring the gap.** There is currently no public, reproducible record of how AI reliability fluctuates over time.

## 3. Methodology & Architecture

### A. The Task Set
The benchmark uses 30 fixed prompts divided into four categories:
1.  **Long-Document Summarization (T1–T8):** Tests constraint retention, formatting, and hallucination (e.g., extracting specific dates from a legal notice).
2.  **Code Debugging (T9–T16):** Tests mechanical execution and reasoning (e.g., finding off-by-one errors, fixing memory leaks).
3.  **Multi-Turn Instruction Retention (T17–T24):** Tests "forgetting" (e.g., keeping a response under a specific word count across two turns).
4.  **Code-Mixed Input (T25–T30):** Tests comprehension of Devanagari/English mixed inputs (Hinglish).

### B. The Models (as of Week 1)
*   **OpenRouter:** `nvidia/nemotron-3-ultra-550b-a55b:free`
*   **Groq:** `openai/gpt-oss-120b`
*   *(Note: API responses log the `system_fingerprint` and `returned_model` to account for backend routing changes).*

### C. The Noise Band (Variance Control)
LLMs are non-deterministic. To ensure a score drop isn't just random variance, the script runs **each prompt 3 times** at `temperature=0.0` and averages the score.

### D. Scoring System
Every output is evaluated on a strict 0–3 rubric:
*   **0:** Total Failure (irrelevant, refused, or cut off).
*   **1:** Severe Degradation (missed the core instruction).
*   **2:** Minor Degradation (missed a detail, hallucinated slightly).
*   **3:** Perfect (followed all constraints).

To prevent human subjectivity, we also use **Automated Pass/Fail Checks** (e.g., running `json.loads()` to verify T2, or executing the Python code to verify T9).

## 4. Repository Structure
*   `prompts/v1.md`: The frozen set of 30 benchmark prompts.
*   `scoring/RUBRIC.md`: The official grading rubric.
*   `scripts/run_eval.py`: The API evaluation script (handles API key rotation, 3-run noise band, and logging).
*   `scripts/auto_score.py`: The deterministic script for automated pass/fail checks.
*   `runs/raw/`: The raw JSON outputs from the models.
*   `runs/scores_v1.csv`: The manually graded baseline scores.

## 5. Key Constraints & Lessons Learned
*   **API Rate Limits:** Free tiers (OpenRouter/Groq) have strict daily limits (e.g., 50 requests/day). The architecture uses an API Key Rotator to manage multiple keys if necessary.
*   **Backend Routing:** Aggregators like OpenRouter can route the same model to different backend servers with different quantizations. We log `system_fingerprint` to track when this happens.
*   **Parsing Fragility:** Automated checks require robust Regex that can strip out Markdown blocks (` ```json `) and conversational text to find the actual data.

## 6. The Goal
The goal of this project is to build a public, open-source record of AI reliability. If successful, it will produce defensible, longitudinal data that can be cited by researchers, engineers, and recruiters to understand how AI models behave in production, long after their release date.