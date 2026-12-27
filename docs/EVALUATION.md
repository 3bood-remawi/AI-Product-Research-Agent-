# Evaluation (2026-12-27), modes: llm, rules

Extraction accuracy: 38/40 fields. Top recommendation as expected: 8/10.

| Query | Fields | Expected | Got | Match | Seconds | Tokens |
|---|---|---|---|---|---|---|
| laptop under 800 USD with 16GB RAM | 4/4 | Sample Book A | Sample Book A | yes | 63.0 | 0 |
| I need a cheap laptop, max 700 dollars | 4/4 | Sample Book D | Sample Book D | yes | 30.0 | 0 |
| أريد لابتوب بميزانية 800 دولار ورام 16 جيجا | 3/4 | Sample Book A | Sample Book D | no | 41.71 | 0 |
| هاتف تحت 1500 شيكل | 4/4 | Sample Phone A | Sample Phone A | yes | 49.12 | 387 |
| بدي موبايل ما يزيد سعره عن 2500 شيكل برام 12 | 4/4 | Sample Phone C | Sample Phone C | yes | 8.68 | 445 |
| Looking for a mobile with 8 gigs of memory, 1000 NIS at most | 4/4 | Sample Phone A | Sample Phone A | yes | 9.41 | 437 |
| headphones under 50 JD | 4/4 | Sample Sound A | Sample Sound A | yes | 7.15 | 380 |
| سماعات بحدود 80 دينار | 4/4 | Sample Sound A | Sample Sound A | yes | 5.27 | 384 |
| laptop under 800 | 3/4 | None | Sample Book D | no | 5.46 | 380 |
| laptop under 100 USD | 4/4 | None | None | yes | 5.77 | 381 |

## Mode and fallback note

This run reported `modes: llm, rules`. The required `llm` mode was achieved, but the run also contained rules fallback. `evaluate.py` does not record the per-case fallback reason or failing LLM error, so no unsupported reason is asserted here.

With matching process-level settings, Ollama was local and the live search response reported `mode: llm` and `search_web: 15 records`.