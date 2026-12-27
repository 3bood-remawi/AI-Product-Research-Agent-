# Architecture
```mermaid
flowchart LR
 U[React dashboard] --> API[FastAPI] --> X[Extract: LLM, rules fallback]
 X -->|unclear| C[Ask to clarify]
 X --> P[Agent loop, max 5 steps]
 P --> S1[search_catalog]
 P --> S2[search_web: SerpApi]
 S1 & S2 --> N[Normalize, dedupe, flag conflicts] --> R[Compare and rank] --> DB[(SQLite)] --> U
```
Design choices: the LLM reads requests and picks tools; prices, filtering and ranking are plain code, so it cannot invent them.
Data sources: seeded sample catalog; SerpApi Google Shopping (confirm it is approved).
