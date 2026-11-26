"""Standalone fullstack app for SunCost."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from shared.backend import create_site_app  # noqa: E402

META = {'slug': 'suncost', 'name': 'SunCost', 'tagline': 'Size the solar system, and prove it beats the generator.', 'category': 'product', 'year': '2026', 'status': 'Live tool', 'accent': '#e0932b'}
app = create_site_app(HERE, META)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8800)
