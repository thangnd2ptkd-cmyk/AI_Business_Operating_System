from fastapi import FastAPI
from sqlalchemy import text

from app.core.db import engine
from app.core.ssot import ssot_repo_status

app = FastAPI(title="He Dieu Hanh AI — Project Audit System", version="0.0.1")


@app.get("/health")
def health() -> dict:
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        db_ok = True
    except Exception:
        db_ok = False

    return {"status": "ok", "db": db_ok, "ssot": ssot_repo_status()}
