from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from db import get_db, init_db

app = FastAPI(title="Farmer Support KB")

templates = Jinja2Templates(directory="templates")

@app.on_event("startup")
def startup_event():
    init_db()

@app.get("/", response_class=HTMLResponse)
def home(request: Request, q: str = ""):
    results = []

    if q.strip():
        conn = get_db()
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT issue, solution
            FROM queries
            WHERE LOWER(issue) LIKE ?
            """,
            (f"%{q.lower()}%",)
        )

        results = cursor.fetchall()
        conn.close()

    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "query": q,
            "results": results
        }
    )
