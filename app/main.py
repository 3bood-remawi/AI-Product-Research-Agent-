import csv, io, json, sqlite3, os
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, Response
from pydantic import BaseModel, Field
from . import agent
from .tools import ROOT, now

app = FastAPI(title="Product Research Agent")
def db():
    c = sqlite3.connect(os.getenv("DB_PATH", ROOT/"history.db"))
    c.execute("create table if not exists searches(id integer primary key, at text, query text, result text)")
    return c

class Query(BaseModel):
    query: str = Field(min_length=3, max_length=500)

@app.post("/api/search")
def search(q: Query):
    res = agent.run(q.query)
    with db() as c:
        res["id"] = c.execute("insert into searches(at,query,result) values(?,?,?)",
            (now(), q.query, json.dumps(res, ensure_ascii=False))).lastrowid
    return res

@app.get("/api/history")
def history():
    with db() as c:
        return [{"id": i, "at": a, "query": q} for i, a, q in c.execute("select id,at,query from searches order by id desc limit 30")]

@app.get("/api/search/{sid}")
def one(sid: int, format: str = "json"):
    with db() as c: row = c.execute("select result from searches where id=?", (sid,)).fetchone()
    if not row: raise HTTPException(404, "search not found")
    res = json.loads(row[0]); res["id"] = sid
    if format != "csv": return res
    out = io.StringIO(); cols = ["name","price","currency","availability","score","url","retrieved_at"]
    w = csv.DictWriter(out, cols, extrasaction="ignore"); w.writeheader()
    for r in res["results"]:
        safe = {k: ("'"+v if isinstance(v, str) and v[:1] in "=+-@" else v) for k, v in r.items()}
        w.writerow(safe)
    return Response("\ufeff"+out.getvalue(), media_type="text/csv",
        headers={"Content-Disposition": f"attachment; filename=search-{sid}.csv"})

@app.get("/")
def home(): return FileResponse(ROOT/"static/index.html")
