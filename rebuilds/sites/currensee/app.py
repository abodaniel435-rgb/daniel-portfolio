"""Standalone fullstack app for CurrenSee."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from shared.backend import create_site_app  # noqa: E402

META = {'slug': 'currensee', 'name': 'CurrenSee', 'tagline': 'A calmer workspace for watching currency move.', 'category': 'product', 'year': '2025', 'status': 'Live site', 'accent': '#86c9e4'}
app = create_site_app(HERE, META)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8800)
