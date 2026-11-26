"""Standalone fullstack app for Moonlight Events."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from shared.backend import create_site_app  # noqa: E402

META = {'slug': 'moonlight-events', 'name': 'Moonlight Events', 'tagline': 'A year of nights worth travelling for.', 'category': 'community', 'year': '2026', 'status': 'Live site', 'accent': '#e0b465'}
app = create_site_app(HERE, META)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8800)
