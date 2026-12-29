# Python Control Dashboard — Phase 1

Bilingual (Vietnamese/English), dark/light-ready FastAPI starter.
Includes SQLite, password hashing, JWT auth, health endpoint, protected dashboard,
and starter web UI.

## Run locally
Python 3.10+ recommended.

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000 (UI), /docs (API docs), /api/health (health check).
Register from the UI to create the first account.

## Railway
Push this folder to GitHub, create a Railway project from the repository,
set a strong SECRET_KEY and a persistent DATABASE_URL (prefer PostgreSQL),
then deploy. Start command:
`uvicorn app.main:app --host 0.0.0.0 --port $PORT`

SQLite on an ephemeral container filesystem may be lost during redeploys.
Use PostgreSQL or a persistent volume for durable hosted data.

This is a generic Python app dashboard foundation. It does not include social
platform automation, CAPTCHA solving, or automated engagement features.
