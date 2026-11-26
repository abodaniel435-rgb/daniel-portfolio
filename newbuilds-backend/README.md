# Real backend

The five live sites are static because GitHub Pages cannot run Python. They still have a working
browser-persisted backend in `../assets/app.js`: accounts, sessions, saved enquiries/bookings/orders
and a dashboard per site.

This FastAPI app is the server-side version for a Python host or local development.

```powershell
pip install -r requirements.txt
uvicorn app:app --reload
```

Endpoints:

- `POST /api/auth/register`
- `POST /api/auth/login`
- `POST /api/records`
- `GET /api/records/{site}/{email}`

It uses SQLite at `newbuilds.db`. GitHub Pages cannot execute this file; deploy it to Render,
Railway, Fly.io or cPanel if you want server-side storage.
