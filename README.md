# Product Research Agent
## Run
    pip install -r requirements.txt
    cp .env.example .env
    uvicorn app.main:app --env-file .env
Open http://localhost:8000 (API docs: /docs). Tests: `python -m pytest`.
Without keys it runs on the sample catalog with rule-based extraction. That mode is NOT AI: set LLM_* (any OpenAI-compatible endpoint) before submitting.

## Flow
    query -> extract (LLM, rules fallback) -> agent loop (max 5): search_catalog, search_web
          -> normalize/dedupe -> compare/rank -> SQLite -> dashboard, JSON/CSV
Score = 50 specs + 20 budget saving + 20 in stock + 10 fresh, minus 40 if no price.

## Limits
- Catalog data is invented sample data. No currency conversion.
- Live results have no verified specs and unknown availability; they are USD only.
- No login: run locally only.
