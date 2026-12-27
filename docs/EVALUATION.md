# Evaluation (2026-12-27), modes: rules

Extraction accuracy: 34/40 fields. Top recommendation as expected: 7/10.

| Query | Fields | Expected | Got | Match | Seconds | Tokens |
|---|---|---|---|---|---|---|
| laptop under 800 USD with 16GB RAM | 4/4 | Sample Book A | Sample Book A | yes | 0.0 | 0 |
| I need a cheap laptop, max 700 dollars | 4/4 | Sample Book D | Sample Book D | yes | 0.0 | 0 |
| أريد لابتوب بميزانية 800 دولار ورام 16 جيجا | 3/4 | Sample Book A | Sample Book D | no | 0.0 | 0 |
| هاتف تحت 1500 شيكل | 4/4 | Sample Phone A | Sample Phone A | yes | 0.0 | 0 |
| بدي موبايل ما يزيد سعره عن 2500 شيكل برام 12 | 2/4 | Sample Phone C | Sample Phone A | no | 0.0 | 0 |
| Looking for a mobile with 8 gigs of memory, 1000 NIS at most | 1/4 | Sample Phone A | None | no | 0.0 | 0 |
| headphones under 50 JD | 4/4 | Sample Sound A | Sample Sound A | yes | 0.01 | 0 |
| سماعات بحدود 80 دينار | 4/4 | Sample Sound A | Sample Sound A | yes | 0.0 | 0 |
| laptop under 800 | 4/4 | None | None | yes | 0.0 | 0 |
| laptop under 100 USD | 4/4 | None | None | yes | 0.0 | 0 |

## Failed query analysis

- `أريد لابتوب بميزانية 800 دولار ورام 16 جيجا`: field extraction scored 3/4. The rules extractor did not extract `ram_gb` from the Arabic `رام 16 جيجا` wording, and returned `Sample Book D` instead of `Sample Book A`.
- `بدي موبايل ما يزيد سعره عن 2500 شيكل برام 12`: field extraction scored 2/4. The rules extractor did not extract the budget or `ram_gb`; it returned `Sample Phone A` instead of `Sample Phone C`.
- `Looking for a mobile with 8 gigs of memory, 1000 NIS at most`: field extraction scored 1/4. The rules extractor does not recognize "mobile" as the phone category, does not recognize "at most" as a budget phrase, and does not parse "8 gigs of memory" for `ram_gb`; it entered clarify status and had no top result.

## Mode note

The run reported `modes: rules`, not `llm`. LLM mode was not verified because the project root used for this run did not contain `.env`.