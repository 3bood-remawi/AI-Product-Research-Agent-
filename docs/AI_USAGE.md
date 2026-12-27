# AI usage and cost
- Runtime model and provider: Ollama, local model `qwen2.5:7b`.
- Prompt version: v1 (app/agent.py).
- Latency and tokens: see EVALUATION.md and live API response.
- Cost: run locally through Ollama; no API charge.
- Local Ollama/API verification: Ollama 0.40.26 was installed at the user-local executable path, `qwen2.5:7b` was pulled and present, and the local Ollama API reported the model.
- Configuration note: an initial run using the target project's `.env` alone did not activate the app's expected `LLM_MODEL`/`SERPAPI_KEY` variables (the live trace used rules and reported SerpApi unset). A verified rerun supplied matching app variable names at process level: `LLM_MODEL=qwen2.5:7b`, an Ollama OpenAI-compatible base URL, and `SERPAPI_KEY`.
- Development: an AI coding assistant wrote much of the code. The user reported no manually checked items or code changes confirmed for version 2.
- LLM: verified with process-level settings in the live rerun (`meta.mode: llm`). The evaluator rerun reported `modes: llm, rules`; fallback was observed in that run, but `evaluate.py` did not record a per-case fallback reason.
- SerpApi: live rerun trace reported `search_web: 15 records`.
