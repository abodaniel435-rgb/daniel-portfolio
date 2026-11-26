"""Standalone fullstack app for RiderPool."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from shared.backend import create_site_app  # noqa: E402

META = {'slug': 'riderpool', 'name': 'RiderPool', 'tagline': 'Fill the empty seat and split the fare without an argument.', 'category': 'community', 'year': '2026', 'status': 'Live tool', 'accent': '#3c4a99'}
app = create_site_app(HERE, META)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8800)
