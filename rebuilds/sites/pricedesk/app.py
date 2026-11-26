"""Standalone fullstack app for PriceDesk."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from shared.backend import create_site_app  # noqa: E402

META = {'slug': 'pricedesk', 'name': 'PriceDesk', 'tagline': 'The MarketRate maths, moved onto the server a market association can actually trust.', 'category': 'product', 'year': '2026', 'status': 'Deploy-ready', 'accent': '#a8431f'}
app = create_site_app(HERE, META)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8800)
