# API (interactive version at /docs)
- POST /api/search  {"query": "3-500 chars"} -> id, status (ok|clarify|no_match), message, request, results, tool_results, trace, meta
- GET /api/history -> last 30 searches
- GET /api/search/{id} -> saved result (JSON); ?format=csv for CSV
- Errors: 422 invalid input, 404 unknown id
