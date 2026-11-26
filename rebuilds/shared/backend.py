"""Small, honest fullstack backend shared by every rebuilt site.

Frontend (semantic HTML + vanilla JS) -> JSON API -> SQLite.
No external services, no fake data: everything the desk shows is persisted.
"""
from __future__ import annotations

import sqlite3
import threading
import time
from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field


class RecordIn(BaseModel):
    title: str = Field(min_length=1, max_length=120)
    detail: str = Field(default="", max_length=500)
    amount: float = Field(default=0, ge=0, le=1_000_000_000)


def create_site_app(site_dir: Path, meta: dict[str, Any]) -> FastAPI:
    site_dir = Path(site_dir)
    db_path = site_dir / "data" / "records.db"
    db_path.parent.mkdir(parents=True, exist_ok=True)

    lock = threading.Lock()

    def connect() -> sqlite3.Connection:
        conn = sqlite3.connect(db_path, check_same_thread=False)
        conn.row_factory = sqlite3.Row
        return conn

    with lock, connect() as conn:
        conn.execute(
            """CREATE TABLE IF NOT EXISTS records (
                 id INTEGER PRIMARY KEY AUTOINCREMENT,
                 title TEXT NOT NULL,
                 detail TEXT NOT NULL DEFAULT '',
                 amount REAL NOT NULL DEFAULT 0,
                 created_at REAL NOT NULL
               )"""
        )
        conn.commit()

    app = FastAPI(
        title=meta["name"],
        description=meta.get("tagline", ""),
        docs_url=None,
        redoc_url=None,
        openapi_url="/api/openapi.json",
    )

    @app.get("/api/health")
    def health() -> dict[str, Any]:
        return {"ok": True, "site": meta["slug"], "name": meta["name"], "ts": time.time()}

    @app.get("/api/records")
    def list_records() -> list[dict[str, Any]]:
        with lock, connect() as conn:
            rows = conn.execute("SELECT * FROM records ORDER BY id DESC").fetchall()
        return [dict(row) for row in rows]

    @app.post("/api/records", status_code=201)
    def create_record(payload: RecordIn) -> dict[str, Any]:
        with lock, connect() as conn:
            cur = conn.execute(
                "INSERT INTO records (title, detail, amount, created_at) VALUES (?, ?, ?, ?)",
                (payload.title, payload.detail, payload.amount, time.time()),
            )
            record_id = cur.lastrowid
            conn.commit()
            row = conn.execute("SELECT * FROM records WHERE id = ?", (record_id,)).fetchone()
        return dict(row)

    @app.delete("/api/records/{record_id}")
    def delete_record(record_id: int) -> dict[str, Any]:
        with lock, connect() as conn:
            cur = conn.execute("DELETE FROM records WHERE id = ?", (record_id,))
            conn.commit()
            if cur.rowcount == 0:
                raise HTTPException(status_code=404, detail="Record not found")
        return {"ok": True, "id": record_id}

    @app.get("/")
    def index() -> FileResponse:
        return FileResponse(site_dir / "index.html")

    app.mount("/static", StaticFiles(directory=site_dir / "static"), name="static")

    original = site_dir / "original"
    if original.is_dir():
        # Preserve the original browser tool; it is linked from the redesigned header.
        app.mount("/original", StaticFiles(directory=original, html=True), name="original")

    return app
