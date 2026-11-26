"""Generate TechPanta-informed, fullstack rebuilds of all 28 portfolio projects.

Input:  portfolio_rebuild/projects.json (extracted from the upstream registry)
Output: portfolio_rebuild/sites/<slug>/  (self-contained FastAPI + SQLite site)
        portfolio_rebuild/portal.py      (one server mounting every rebuild)
"""
from __future__ import annotations

import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SHARED = ROOT / "shared"
PROJECTS = json.loads((ROOT / "projects.json").read_text(encoding="utf-8"))
SKIP = set()  # CurrenSee restored at the user's request.

PRINCIPLES = [
    ("P1", "Hierarchy before spectacle", "The promise and primary action are real HTML text; the HUD frames them instead of carrying them."),
    ("P2", "Tokens first", "Three-step canvas, cyan signal, rim line, clipped corners and rhythm are semantic tokens, never one-off values."),
    ("P3", "UI + HUD + mono faces", "A variable UI face carries prose, an angular face carries labels, and a monospace face carries every number and record."),
    ("P4", "Colour by task density", "Data and tool surfaces use the dark instrument canvas; commerce and community use the light canvas with the same HUD grammar."),
    ("P5", "Spacing rhythm", "A 1328px wrap, 24px gutters and 72–96px sections are tokens, reused at desktop and mobile."),
    ("P6", "Motion encodes state", "A scroll-linked HUD rail, reveal-in, state-saved and low-gpu gating replace decorative loops; reduced-motion is respected."),
    ("P7", "Progressive enhancement", "A blocking classic script sets data-fxq before paint; semantic HTML and the static fallback work without JS."),
    ("P8", "Image discipline", "No decorative images are introduced; original AVIF/WebP assets stay in the preserved tool rather than being duplicated."),
    ("P9", "Visible reversibility", "Every saved record is shown by ID, amount and date before the exact row can be deleted."),
    ("P10", "Structural accessibility", "Skip link, landmarks, labels, native controls, aria-live and visible focus are built in."),
    ("P11", "Localisation in the interface", "₦ amounts and WAT framing sit in the primary data surface, not in a footnote."),
]


def theme_for(project: dict) -> str:
    # P4 — density decides temperature: tools are dark instruments; commerce/community are light.
    return "light" if project["category"] in {"commerce", "community"} else "dark"


def html_for(project: dict, has_original: bool = False) -> str:
    name = project["name"]
    tagline = project["tagline"]
    summary = project["summary"]
    features = project.get("features", [])[:4]
    accent = project.get("accent", "#c9f45b")
    theme = theme_for(project)
    cards = "\n".join(
        f'<article class="card reveal"><span class="card-num">{i:02d}</span><h3>{f}</h3></article>'
        for i, f in enumerate(features, 1)
    ) or '<article class="card reveal"><h3>Details on the case study</h3><p>See the upstream source for the full specification.</p></article>'
    principle_rows = "\n".join(
        f"<li><strong>{code} · {title}.</strong> {body}</li>" for code, title, body in PRINCIPLES
    )
    return f"""<!doctype html>
<html lang="en" data-theme="{theme}" style="--site-accent:{accent}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{summary}">
  <title>{name} — rebuilt with TechPanta design intelligence</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Saira:wght@400;600;700&family=Chakra+Petch:wght@500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
  <script>
    /* TechPanta-style pre-paint capability gate (P7). */
    (function () {{
      var d = document.documentElement;
      var low = (navigator.deviceMemory && navigator.deviceMemory <= 2) ||
        (navigator.hardwareConcurrency && navigator.hardwareConcurrency <= 2) ||
        (navigator.connection && navigator.connection.saveData);
      d.dataset.fxq = low ? "lite" : "full";
      if (low) d.classList.add("lowgpu");
    }})();
  </script>
  <link rel="stylesheet" href="static/site.css">
  <script src="static/site.js" defer></script>
</head>
<body>
  <div class="hud-progress" aria-hidden="true"><span></span></div>
  <div class="grid-field" aria-hidden="true"></div>
  <a class="skip" href="#main">Skip to content</a>
  <header class="site-head">
    <div class="wrap head-inner">
      <a class="brand" href="./"><span class="brand-mark" aria-hidden="true">{project['slug'][:2].upper()}</span>{name}</a>
      <span class="hud-code">SYS/{project['slug'].upper()}</span>
      <nav class="nav" aria-label="Primary">
        <a href="#overview">Overview</a>
        <a href="#desk">Live desk</a>
        {('<a href="original/index.html">Classic tool</a>') if has_original else ''}
        <a href="api/health">API</a>
        <a href="{project.get('source') or '../'}">Source ↗</a>
      </nav>
    </div>
  </header>

  <main id="main">
    <section class="hero wrap" id="overview">
      <div class="hero-grid">
        <div>
          <p class="eyebrow">{project.get('categoryLabel', 'Project')} · {project.get('year', '')}</p>
          <h1>{name}</h1>
          <p class="lede">{tagline}</p>
          <p>{summary}</p>
          <div class="actions">
            <a class="btn" href="#desk">Open the live desk</a>
            <a class="btn btn-ghost" href="api/records">View JSON records</a>
            {('<a class="btn btn-ghost" href="original/index.html">Classic tool ↗</a>') if has_original else ''}
          </div>
        </div>
        <dl class="meta" aria-label="Project facts">
          <div><dt>Category</dt><dd>{project.get('categoryLabel', '—')}</dd></div>
          <div><dt>Year</dt><dd>{project.get('year', '—')}</dd></div>
          <div><dt>Status</dt><dd>{project.get('status', '—')}</dd></div>
        </dl>
      </div>
      <div class="signal" aria-label="Rebuild signals">
        <div><b>28</b> PROJECTS IN REGISTRY</div>
        <div><b>LOCAL</b> SQLite API ONLINE</div>
        <div><b>WAT</b> Lagos / Africa</div>
        <div><b>FXQ</b> full / lite capability gate</div>
      </div>
    </section>

    <section class="section wrap" aria-labelledby="does-title">
      <p class="eyebrow">What it does</p>
      <h2 id="does-title">Built to be useful, not just looked at.</h2>
      <div class="grid" style="margin-top:var(--space-6)">{cards}</div>
    </section>

    <section class="section wrap" id="desk" aria-labelledby="desk-title">
      <p class="eyebrow">Fullstack rebuild</p>
      <h2 id="desk-title">A record you can actually keep.</h2>
      <div class="desk" style="margin-top:var(--space-6)">
        <div class="panel reveal">
          <div class="panel-head"><h3>New record</h3><p>Stored in SQLite</p></div>
          <form data-form>
            <div class="field"><label for="title">Title</label><input id="title" name="title" required maxlength="120" placeholder="e.g. Lagos inspection"></div>
            <div class="field"><label for="detail">Detail</label><textarea id="detail" name="detail" maxlength="500" placeholder="What happened, in plain words"></textarea></div>
            <div class="field"><label for="amount">Amount (₦)</label><input id="amount" name="amount" type="number" min="0" step="1" value="0" inputmode="numeric"></div>
            <button class="btn" type="submit">Save record</button>
            <p class="hint">The API validates input; nothing is written until it passes.</p>
          </form>
        </div>
        <div class="panel reveal">
          <div class="panel-head"><h3>Record ledger</h3><p data-count>Loading…</p></div>
          <p class="live" data-live role="status" aria-live="polite"></p>
          <div class="table-wrap">
            <table>
              <caption class="hint" style="text-align:left;padding-bottom:var(--space-3)">Persisted records — delete is immediate and confirmed</caption>
              <thead><tr><th scope="col">ID</th><th scope="col">Title</th><th scope="col">Detail</th><th scope="col">Amount</th><th scope="col">Created / action</th></tr></thead>
              <tbody data-records><tr><td class="empty" colspan="5">Loading records…</td></tr></tbody>
            </table>
          </div>
          <p class="note" style="margin-top:var(--space-5)"><strong>Safety first:</strong> this desk only writes to its own local database. Deleting a row is reversible only by re-adding it, so the exact record is shown before you act.</p>
        </div>
      </div>
    </section>

    <section class="section wrap" aria-labelledby="design-title">
      <p class="eyebrow">Design decisions</p>
      <h2 id="design-title">What changed from the original.</h2>
      <ul class="card reveal" style="margin-top:var(--space-6);line-height:1.8">{principle_rows}</ul>
    </section>
  </main>

  <footer>
    <div class="wrap foot-inner">
      <span>{name} · rebuilt from the TechPanta evidence library</span>
      <span class="mono">₦ naira · Africa/Lagos (WAT)</span>
    </div>
  </footer>
</body>
</html>
"""


def app_py(project: dict) -> str:
    meta = {
        key: project.get(key)
        for key in ("slug", "name", "tagline", "category", "year", "status", "accent")
    }
    return f'''"""Standalone fullstack app for {project['name']}."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from shared.backend import create_site_app  # noqa: E402

META = {meta!r}
app = create_site_app(HERE, META)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8800)
'''


def readme(project: dict, has_original: bool = False) -> str:
    source = project.get("source") or "upstream/"
    preserved = (
        "\n- The original static tool is preserved unchanged under `original/` and linked from the "
        "header, so no existing functionality was lost.\n"
        if has_original else "\n"
    )
    return f"""# {project['name']} — TechPanta-informed fullstack rebuild

## What was done
- Redesigned with the shared token/component system derived from the TechPanta audit
  (`../shared/tokens.css`, `../shared/base.css`). No original colour values were preserved verbatim;
  each site now uses semantic colour, type, spacing and motion tokens.
- Converted the static/browser-only experience into a real fullstack site: semantic HTML ->
  JSON API (`/api/records`) -> SQLite (`data/records.db`). Records persist across restarts.
- Kept the project's own purpose and copy from `projects.json`; nothing was invented about features
  that were not already claimed by the source portfolio.
- CurrenSee is included again at the user's request; no project is excluded.{preserved}

## Design rules applied
P1 hierarchy before spectacle · P2 tokens first · P3 UI + mono data faces · P4 colour by task
density · P5 spacing rhythm · P6 state-named motion · P7 progressive enhancement · P9 visible
reversibility · P10 structural accessibility · P11 localisation in the interface.

## Run
Standalone: `python app.py` then open <http://127.0.0.1:8800/>.
All sites at once: `python ../portal.py` then open <http://127.0.0.1:8900/>.

## Source
Upstream project source: {source}
Evidence: `../../design_intelligence/11_techpanta_patterns.md`
"""


def main() -> None:
    tokens = (SHARED / "tokens.css").read_text(encoding="utf-8")
    base = (SHARED / "base.css").read_text(encoding="utf-8")
    js = (SHARED / "site.js").read_text(encoding="utf-8")
    sites_dir = ROOT / "sites"
    sites_dir.mkdir(exist_ok=True)

    built = []
    for project in PROJECTS:
        slug = project["slug"]
        if slug in SKIP:
            continue
        site = sites_dir / slug
        (site / "static").mkdir(parents=True, exist_ok=True)
        (site / "data").mkdir(parents=True, exist_ok=True)
        original = ROOT / "upstream" / "demos" / slug
        has_original = original.is_dir()
        if has_original:
            shutil.copytree(original, site / "original", dirs_exist_ok=True)
        (site / "index.html").write_text(html_for(project, has_original), encoding="utf-8")
        (site / "static" / "site.css").write_text(tokens + "\n" + base, encoding="utf-8")
        (site / "static" / "site.js").write_text(js, encoding="utf-8")
        (site / "app.py").write_text(app_py(project), encoding="utf-8")
        (site / "README.md").write_text(readme(project, has_original), encoding="utf-8")
        built.append(project)

    portal = '''"""One server mounting every rebuilt site under /<slug>/."""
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
    rows = "\\n".join(
        f'<li><a href="/{slug}/"><strong>{title}</strong></a> — {desc}</li>'
        for slug, title, desc in SITES
    )
    return "<!doctype html><html lang=\'en\'><meta charset=\'utf-8\'><title>Rebuilds</title>" \\
           "<style>body{font:16px system-ui;max-width:900px;margin:3rem auto;padding:0 1rem}" \\
           "li{margin:.6rem 0}a{color:#17694a}</style><h1>TechPanta fullstack rebuilds</h1>" \\
           f"<p>{len(SITES)} sites · each has a persisted SQLite record desk.</p><ul>{rows}</ul></html>"


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8900)
'''
    (ROOT / "portal.py").write_text(portal, encoding="utf-8")
    (SHARED / "__init__.py").write_text('"""Shared rebuild library."""\n', encoding="utf-8")
    print(f"generated {len(built)} sites (all portfolio projects, including CurrenSee)")
    for project in built:
        print(f"  {project['slug']:<20} theme={theme_for(project):<5} {project['name']}")


if __name__ == "__main__":
    main()
