import datetime as dt, re

def normalize(rows):
    seen = {}
    for r in rows:
        if not r.get("name"): continue
        key = (re.sub(r"\W+", "", r["name"].lower()), r.get("currency"))
        old = seen.get(key)
        if not old:
            seen[key] = r; continue
        clash = old.get("conflict", False) or old.get("price") != r.get("price")
        newest = r if r.get("retrieved_at", "") > old.get("retrieved_at", "") else old
        seen[key] = {**newest, "conflict": clash}
    return list(seen.values())

def compare(rows, req):
    out, now = [], dt.datetime.now(dt.timezone.utc)
    budget, cur, want = req.get("budget"), req.get("currency"), req.get("specs") or {}
    for r in rows:
        price, flags = r.get("price"), []
        if cur and r.get("currency") != cur: continue   # no invented exchange rates
        if budget and price and price > budget: continue
        if r.get("availability") == "out_of_stock": continue
        if price is None: flags.append("price missing")
        if r.get("conflict"): flags.append("sources disagree on price")
        if r.get("availability") == "unknown": flags.append("availability unknown")
        age = (now - dt.datetime.fromisoformat(r["retrieved_at"])).days
        if age > 7: flags.append(f"stale ({age} days)")
        met = 0
        for k, v in want.items():
            have = r.get("specs", {}).get(k)
            if have is None: flags.append(f"{k} unverified")
            elif have >= v: met += 1
            else: break
        else:
            spec = met / len(want) if want else 1
            saving = 1 - price / budget if price and budget else 0
            score = 50*spec + 20*saving + 20*(r.get("availability") == "in_stock") + 10*(age <= 7)
            if price is None: score -= 40
            why = f"specs verified {met}/{len(want)}, " + (f"{saving:.0%} under budget" if price and budget else "no price comparison")
            out.append({**r, "score": round(score, 1), "why": why, "flags": flags})
    return sorted(out, key=lambda x: -x["score"])
