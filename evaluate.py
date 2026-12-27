"""Run: python evaluate.py  -> writes docs/EVALUATION.md from a real run."""
import datetime as dt
from dotenv import load_dotenv
load_dotenv()
from app import agent
# query, category, budget, currency, specs, expected top sample product (None = expect no recommendation)
CASES = [
 ("laptop under 800 USD with 16GB RAM","laptop",800,"USD",{"ram_gb":16},"Sample Book A"),
 ("I need a cheap laptop, max 700 dollars","laptop",700,"USD",{},"Sample Book D"),
 ("أريد لابتوب بميزانية 800 دولار ورام 16 جيجا","laptop",800,"USD",{"ram_gb":16},"Sample Book A"),
 ("هاتف تحت 1500 شيكل","phone",1500,"ILS",{},"Sample Phone A"),
 ("بدي موبايل ما يزيد سعره عن 2500 شيكل برام 12","phone",2500,"ILS",{"ram_gb":12},"Sample Phone C"),
 ("Looking for a mobile with 8 gigs of memory, 1000 NIS at most","phone",1000,"ILS",{"ram_gb":8},"Sample Phone A"),
 ("headphones under 50 JD","headphones",50,"JOD",{},"Sample Sound A"),
 ("سماعات بحدود 80 دينار","headphones",80,"JOD",{},"Sample Sound A"),
 ("laptop under 800","laptop",800,None,{},None),
 ("laptop under 100 USD","laptop",100,"USD",{},None),
]
lines, fields, top_ok, modes = [], 0, 0, set()
for q, cat, budget, cur, specs, top in CASES:
    r = agent.run(q); req = r["request"]; modes.add(r["meta"]["mode"])
    got = [req["category"], req["budget"], req["currency"], req["specs"]]
    ok = sum(a == b for a, b in zip(got, [cat, budget, cur, specs])); fields += ok
    first = r["results"][0]["name"] if r["status"] == "ok" else None
    # live results are not labeled: relevance is judged on the sample product only
    hit = first == top; top_ok += hit
    tok = sum(u.get("total_tokens", 0) for u in r["meta"]["usage"])
    lines.append(f"| {q} | {ok}/4 | {top} | {first} | {'yes' if hit else 'no'} | {r['meta']['seconds']} | {tok} |")
report = [f"# Evaluation ({dt.date.today()}), modes: {', '.join(modes)}", "",
 f"Extraction accuracy: {fields}/{4*len(CASES)} fields. Top recommendation as expected: {top_ok}/{len(CASES)}.", "",
 "| Query | Fields | Expected | Got | Match | Seconds | Tokens |", "|---|---|---|---|---|---|---|", *lines]
open("docs/EVALUATION.md", "w", encoding="utf-8").write("\n".join(report))
print(report[2])
