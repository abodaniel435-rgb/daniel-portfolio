"""Standalone fullstack app for Hotel Miramar SG."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from shared.backend import create_site_app  # noqa: E402

META = {'slug': 'hotel-miramar', 'name': 'Hotel Miramar SG', 'tagline': "A hotel booking flow that respects the guest's time.", 'category': 'commerce', 'year': '2026', 'status': 'Live demo', 'accent': '#d9b166'}
app = create_site_app(HERE, META)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8800)
