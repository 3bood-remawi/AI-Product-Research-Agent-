# Progress report
Done:
- Installed requirements in the fresh working copy.
- `python -m pytest`: 14 tests passed.
- Ollama 0.40.26 was found at the user-local executable path and `ollama pull qwen2.5:7b` completed; `qwen2.5:7b` was present in `ollama list`.
- `python evaluate.py` with matching process-level LLM/SerpApi settings: extraction accuracy 38/40 fields and top recommendation match 8/10. The report header recorded `modes: llm, rules`.
- Started Uvicorn successfully with `--env-file .env` and matching process-level app settings.
- Ran live search `laptop under 800 USD`; live response reported `mode: llm`, and trace reported `search_web: 15 records`.
- Ollama run is local; no API charge.
- `.gitignore` includes `.env` and `history.db`.

Commits:
- Previous approved commits are in repository history.
- This follow-up documentation update is awaiting commit/push approval.

Blockers:
- The target `.env` alone did not activate the app's expected `LLM_MODEL`/`SERPAPI_KEY` variables in the initial run; the live trace remained `rules` and SerpApi was reported unset.
- The evaluator run with matching process settings reported `llm, rules`; the per-case reason for rules fallback was not recorded by `evaluate.py`.

Next:
- Use matching app variable names in the project `.env` (without printing or changing `.env` here), then re-run and confirm `llm` without fallback.
- Re-run evaluator and preserve per-case fallback reasons if fallback occurs.
- Commit/push follow-up only after approval.
