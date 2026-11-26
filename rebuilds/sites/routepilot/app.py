"""Standalone fullstack app for RoutePilot."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from shared.backend import create_site_app  # noqa: E402

META = {'slug': 'routepilot', 'name': 'RoutePilot', 'tagline': 'Every rider, every parcel, every scan on record.', 'category': 'product', 'year': '2026', 'status': 'Deploy-ready', 'accent': '#f5a524'}
app = create_site_app(HERE, META)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8800)
