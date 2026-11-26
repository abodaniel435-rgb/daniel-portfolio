"""Standalone fullstack app for Kite Courier."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from shared.backend import create_site_app  # noqa: E402

META = {'slug': 'kite-courier', 'name': 'Kite Courier', 'tagline': 'Every parcel accounted for, from booking to doorstep.', 'category': 'commerce', 'year': '2026', 'status': 'Deploy-ready', 'accent': '#3a46b8'}
app = create_site_app(HERE, META)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8800)
