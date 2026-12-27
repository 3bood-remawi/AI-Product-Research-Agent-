# AI usage and cost
- Runtime model and provider: not activated in the verified run. The live API reported `meta.model` as empty and `meta.mode: rules`.
- Prompt version: v1 (app/agent.py).
- Latency and tokens: see EVALUATION.md and live API response. The evaluator run reported modes: rules and zero tokens.
- Cost: provider, model, and prices were not verified for this run, so no cost estimate is made.
- Development: an AI coding assistant wrote much of the code. The user reported no manually checked items or code changes confirmed for version 2.
- LLM: not verified; the evaluator and live API remained in rules mode.
- SerpApi: not verified; the live trace reported `SERPAPI_KEY not set: live search skipped`.
