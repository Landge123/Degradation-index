## Week 1 Complete (Days 1-7)
- **Environment:** Setup was brutal. Took 2 days to fight Python 3.14 issues, torch DLL errors, and Git push conflicts. Fixed by downgrading to Python 3.11 and using the CPU-only torch wheel.
- **APIs:** DeepSeek failed (402 Payment Required). Swapped to OpenRouter (Nemotron free model) and Groq (GPT-OSS). Both working perfectly.
- **Baseline Run:** 30 prompts x 2 models = 60 outputs.
- **Grading:** Spent an hour manually grading. Noticed that Groq often wraps JSON in markdown blocks, while OpenRouter doesn't. This is a formatting degradation I will track.
- **Next week:** Expand to 45 prompts and 3 models.