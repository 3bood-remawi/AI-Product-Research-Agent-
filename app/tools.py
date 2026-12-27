import json, os, re, time, datetime as dt, pathlib, httpx
ROOT = pathlib.Path(__file__).parent.parent
now = lambda: dt.datetime.now(dt.timezone.utc).isoformat()

def search_catalog(category=None, **_):
    rows = json.loads((ROOT/"data/catalog.json").read_text())
    return [r for r in rows if not category or r["category"] == category]

def title_specs(title):
    found = {}
    for key, words in (("ram_gb", "RAM"), ("storage_gb", "SSD|storage")):
        m = re.search(rf"(\d+)\s*GB\s*(?:{words})", title, re.I)
        if m: found[key] = float(m[1])
    return found

def search_web(query, **_):
    key = os.getenv("SERPAPI_KEY")
    if not key: raise RuntimeError("SERPAPI_KEY not set: live search skipped")
    for attempt in range(3):
        try:
            r = httpx.get("https://serpapi.com/search.json", timeout=10,
                params={"engine": "google_shopping", "q": query, "gl": "us", "api_key": key})
            r.raise_for_status()
            break
        except httpx.HTTPError as e:
            # never include the URL in errors: it contains the key
            if attempt == 2: raise RuntimeError(f"live search failed ({type(e).__name__})")
            time.sleep(2 ** attempt)
    return [{"name": x.get("title"), "price": x.get("extracted_price"), "currency": "USD",
             "availability": "unknown", "url": x.get("product_link") or x.get("link"),
             "retrieved_at": now(), "specs": title_specs(x.get("title") or ""), "source": "serpapi"}
            for x in r.json().get("shopping_results", [])[:15]]
