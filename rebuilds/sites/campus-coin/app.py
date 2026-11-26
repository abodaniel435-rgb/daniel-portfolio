"""Standalone fullstack app for Campus Coin."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from shared.backend import create_site_app  # noqa: E402

META = {'slug': 'campus-coin', 'name': 'Campus Coin', 'tagline': "A student's money, finally in one place.", 'category': 'product', 'year': '2026', 'status': 'Live demo', 'accent': '#c9f45b'}
app = create_site_app(HERE, META)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8800)
