"""Standalone fullstack app for ThatGuys Fitness."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from shared.backend import create_site_app  # noqa: E402

META = {'slug': 'thatguys-fitness', 'name': 'ThatGuys Fitness', 'tagline': 'Watch it, then own it — an AI coach for every movement.', 'category': 'community', 'year': '2026', 'status': 'Live site', 'accent': '#e8342b'}
app = create_site_app(HERE, META)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8800)
