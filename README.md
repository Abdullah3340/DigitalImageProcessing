# Amazon Product Scraper – Full Stack (FYP)

This repository contains a full-stack implementation of an Amazon product scraper suitable for a final-year project. It includes:
- FastAPI backend using Playwright for scraping and SQLite for caching
- React (Vite + TailwindCSS) frontend UI
- CSV export
- Dockerfiles
- Demo fallback mode

## Quick Start
### Backend
```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -U pip
pip install -e .
python -m playwright install chromium
cp .env.example .env
# optional:
export FALLBACK_MODE=true
uvicorn app.main:app --reload --port 8000
```

### Frontend
```bash
cd frontend
npm i
cp .env.example .env
npm run dev
```
Open `http://localhost:5173`.

### Docker
- Backend: build with `docker build -t amazon-scraper-backend -f Dockerfile.backend .`
- Frontend: build with `docker build -t amazon-scraper-frontend -f Dockerfile.frontend .`

## Notes
- Scraping Amazon may violate their Terms of Service; use for educational purposes only.
- Respect rate limits; default delay is 3s between requests.
- Set `FALLBACK_MODE=true` to demo UI without hitting Amazon.
