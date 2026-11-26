"""Standalone fullstack app for FeesPlan."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from shared.backend import create_site_app  # noqa: E402

META = {'slug': 'feesplan', 'name': 'FeesPlan', 'tagline': 'School fees planned months ahead, not begged for in week five.', 'category': 'product', 'year': '2026', 'status': 'Live tool', 'accent': '#2f4a8c'}
app = create_site_app(HERE, META)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8800)
