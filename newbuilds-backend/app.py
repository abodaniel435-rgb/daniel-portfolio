"""Optional real backend for the five GitHub-ready sites.

GitHub Pages cannot execute Python, so the live sites use the browser-persisted
layer in assets/app.js. Run this FastAPI app on Render, Railway, cPanel or locally
when you want server-side accounts and records.
"""
from __future__ import annotations

import hashlib
import secrets
import sqlite3
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

DB = Path(__file__).with_name("newbuilds.db")
app = FastAPI(title="Newbuilds API")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


def db() -> sqlite3.Connection:
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    conn.execute(
        "CREATE TABLE IF NOT EXISTS users (id TEXT PRIMARY KEY, site TEXT, name TEXT, email TEXT, salt TEXT, pass TEXT)"
    )
    conn.execute(
        "CREATE TABLE IF NOT EXISTS records (id TEXT PRIMARY KEY, site TEXT, type TEXT, email TEXT, payload TEXT, created_at TEXT)"
    )
    return conn


def digest(password: str, salt: str) -> str:
    return hashlib.sha256((salt + password).encode()).hexdigest()


class Auth(BaseModel):
    site: str
    name: str | None = None
    email: str
    password: str


class Record(BaseModel):
    site: str
    type: str
    email: str
    payload: dict


@app.post("/api/auth/register")
def register(body: Auth) -> dict:
    email = body.email.strip().lower()
    if not email or not body.password or not body.name:
        raise HTTPException(400, "name, email and password are required")
    salt = secrets.token_hex(8)
    with db() as conn:
        if conn.execute("SELECT 1 FROM users WHERE site=? AND email=?", (body.site, email)).fetchone():
            raise HTTPException(409, "email already registered")
        uid = "U" + secrets.token_hex(5).upper()
        conn.execute(
            "INSERT INTO users VALUES (?,?,?,?,?,?)",
            (uid, body.site, body.name, email, salt, digest(body.password, salt)),
        )
    return {"ok": True, "id": uid, "email": email}


@app.post("/api/auth/login")
def login(body: Auth) -> dict:
    email = body.email.strip().lower()
    with db() as conn:
        row = conn.execute(
            "SELECT * FROM users WHERE site=? AND email=?", (body.site, email)
        ).fetchone()
    if not row or row["pass"] != digest(body.password or "", row["salt"]):
        raise HTTPException(401, "invalid credentials")
    return {"ok": True, "id": row["id"], "name": row["name"], "email": email}


@app.post("/api/records")
def create_record(body: Record) -> dict:
    rid = "NB-" + secrets.token_hex(5).upper()
    import datetime

    with db() as conn:
        conn.execute(
            "INSERT INTO records VALUES (?,?,?,?,?,?)",
            (rid, body.site, body.type, body.email, str(body.payload), datetime.datetime.utcnow().isoformat()),
        )
    return {"ok": True, "id": rid}


@app.get("/api/records/{site}/{email}")
def list_records(site: str, email: str) -> list[dict]:
    with db() as conn:
        rows = conn.execute(
            "SELECT * FROM records WHERE site=? AND email=? ORDER BY created_at DESC",
            (site, email.lower()),
        ).fetchall()
    return [dict(r) for r in rows]
