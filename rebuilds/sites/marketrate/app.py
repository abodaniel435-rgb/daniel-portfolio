"""Standalone fullstack app for MarketRate."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from shared.backend import create_site_app  # noqa: E402

META = {'slug': 'marketrate', 'name': 'MarketRate', 'tagline': 'Is this price fair today — and should you haul it to another city?', 'category': 'commerce', 'year': '2026', 'status': 'Live tool', 'accent': '#1f6b3c'}
app = create_site_app(HERE, META)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8800)
