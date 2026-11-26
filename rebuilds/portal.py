"""One server mounting every rebuilt site under /<slug>/."""
from __future__ import annotations

import importlib.util
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import HTMLResponse

ROOT = Path(__file__).resolve().parent
app = FastAPI(title="Daniel portfolio — TechPanta fullstack rebuilds")

SITES: list[tuple[str, str, str]] = []
for path in sorted((ROOT / "sites").glob("*/app.py")):
    slug = path.parent.name
    spec = importlib.util.spec_from_file_location(f"site_{slug}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    app.mount(f"/{slug}/", module.app)
    SITES.append((slug, module.app.title, module.app.description or ""))


@app.get("/", response_class=HTMLResponse)
def index() -> str:
    rows = "\n".join(
        f'<li><a href="/{slug}/"><strong>{title}</strong></a> — {desc}</li>'
        for slug, title, desc in SITES
    )
    return "<!doctype html><html lang='en'><meta charset='utf-8'><title>Rebuilds</title>" \
           "<style>body{font:16px system-ui;max-width:900px;margin:3rem auto;padding:0 1rem}" \
           "li{margin:.6rem 0}a{color:#17694a}</style><h1>TechPanta fullstack rebuilds</h1>" \
           f"<p>{len(SITES)} sites · each has a persisted SQLite record desk.</p><ul>{rows}</ul></html>"


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8900)
