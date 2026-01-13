from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from db import get_db, init_db

app = FastAPI(title="Farmer Support Knowledge Base")
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

@app.on_event("startup")
def startup():
    init_db()

# =========================
# INTERN SEARCH PAGE
# =========================
@app.get("/", response_class=HTMLResponse)
def home(request: Request, q: str = ""):
    results = []

    if q.strip():
        conn = get_db()
        cur = conn.cursor()
        cur.execute(
            "SELECT issue, solution FROM queries WHERE LOWER(issue) LIKE ?",
            (f"%{q.lower()}%",)
        )
        results = cur.fetchall()
        conn.close()

    return templates.TemplateResponse(
        "index.html",
        {"request": request, "query": q, "results": results}
    )

# =========================
# ADMIN DASHBOARD
# =========================
@app.get("/admin", response_class=HTMLResponse)
def admin_dashboard(request: Request):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id, issue, solution FROM queries")
    data = cur.fetchall()
    conn.close()

    return templates.TemplateResponse(
        "admin.html",
        {"request": request, "data": data}
    )

# =========================
# ADD QUERY
# =========================
@app.get("/admin/add", response_class=HTMLResponse)
def add_form(request: Request):
    return templates.TemplateResponse("add.html", {"request": request})

@app.post("/admin/add")
def add_query(issue: str = Form(...), solution: str = Form(...)):
    conn = get_db()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO queries (issue, solution) VALUES (?, ?)",
        (issue.lower(), solution)
    )
    conn.commit()
    conn.close()
    return RedirectResponse("/admin", status_code=303)

# =========================
# EDIT QUERY
# =========================
@app.get("/admin/edit/{qid}", response_class=HTMLResponse)
def edit_form(request: Request, qid: int):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT id, issue, solution FROM queries WHERE id = ?", (qid,))
    row = cur.fetchone()
    conn.close()

    if not row:
        return HTMLResponse("Entry not found", status_code=404)

    return templates.TemplateResponse(
        "edit.html",
        {"request": request, "row": row}
    )

@app.post("/admin/edit/{qid}")
def edit_query(qid: int, issue: str = Form(...), solution: str = Form(...)):
    conn = get_db()
    cur = conn.cursor()
    cur.execute(
        "UPDATE queries SET issue = ?, solution = ? WHERE id = ?",
        (issue.lower(), solution, qid)
    )
    conn.commit()
    conn.close()
    return RedirectResponse("/admin", status_code=303)

# =========================
# DELETE QUERY
# =========================
@app.get("/admin/delete/{qid}")
def delete_query(qid: int):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("DELETE FROM queries WHERE id = ?", (qid,))
    conn.commit()
    conn.close()
    return RedirectResponse("/admin", status_code=303)
