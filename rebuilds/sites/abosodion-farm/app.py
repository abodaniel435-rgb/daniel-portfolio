"""Standalone fullstack app for ABOSODION Farm."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from shared.backend import create_site_app  # noqa: E402

META = {'slug': 'abosodion-farm', 'name': 'ABOSODION Farm', 'tagline': 'Farm-direct poultry and eggs, ordered on WhatsApp.', 'category': 'commerce', 'year': '2026', 'status': 'Live site', 'accent': '#9fca35'}
app = create_site_app(HERE, META)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8800)
