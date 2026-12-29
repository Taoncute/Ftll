# Python Control Dashboard

A bilingual (Vietnamese/English) FastAPI dashboard starter with authentication, health checks, and a responsive interface.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000`.

Set a strong `SECRET_KEY` and a persistent `DATABASE_URL` before production deployment. Never commit your real `.env` file.