# Amazon Product Scraper (FYP)

This project contains a FastAPI backend that scrapes Amazon search results and product details using Playwright, and a React (Vite + Tailwind) frontend UI to interact with it. It includes caching, CSV export, and demo fallback mode.

## Features
- Search Amazon and view results (ASIN, title, price, rating, image)
- Product details page with images, features, description
- CSV export of search results
- SQLite caching to reduce repeated scraping
- Simple rate limiting and user-agent rotation
- Fallback sample data mode for demos (no scraping required)

## Ethics & Terms
Scraping Amazon may violate their Terms of Service. This project is for educational purposes only. Respect robots.txt, rate-limit requests, and avoid abusive behavior. Use responsibly and at your own risk.

## Backend
### Requirements
- Python 3.10+
- Playwright browsers installed

### Setup
```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -U pip
pip install -e .
python -m playwright install chromium
# copy env
cp .env.example .env

# optional: demo mode without live scraping
export FALLBACK_MODE=true

uvicorn app.main:app --reload --port 8000
```

### API
- `GET /api/health`
- `GET /api/search?q=QUERY&page=1`
- `GET /api/product/{asin}`
- `GET /api/export/csv?q=QUERY&page=1`

## Frontend
```bash
cd frontend
npm i
cp .env.example .env
npm run dev
```
Then open `http://localhost:5173`.

## Docker (optional)
See the Dockerfiles in repo root for backend and frontend.
