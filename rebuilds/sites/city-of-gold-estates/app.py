"""Standalone fullstack app for City of Gold Estates."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from shared.backend import create_site_app  # noqa: E402

META = {'slug': 'city-of-gold-estates', 'name': 'City of Gold Estates', 'tagline': "A property firm's listings, enquiries and admin in one place.", 'category': 'commerce', 'year': '2025', 'status': 'Live site', 'accent': '#c9f45b'}
app = create_site_app(HERE, META)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8800)
