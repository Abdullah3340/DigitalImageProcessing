import os
import json
import time
from pathlib import Path
from fastapi import Depends, HTTPException
from .cache import (
    init_db,
    get_cached_search,
    set_cached_search,
    get_cached_product,
    set_cached_product,
)


def bootstrap_db():
    init_db()


def use_cache():
    return {
        "get_search": get_cached_search,
        "set_search": set_cached_search,
        "get_product": get_cached_product,
        "set_product": set_cached_product,
    }


FALLBACK_MODE = os.getenv("FALLBACK_MODE", "false").lower() == "true"


def sample_data_loader():
    base = Path(__file__).resolve().parent / "sample_data"

    def load_search_sample(q: str):
        # try mapped sample by keyword
        key = q.lower().strip().replace(" ", "_")
        path = base / f"search_{key}.json"
        try:
            with open(path, "r") as f:
                return json.load(f)
        except Exception:
            # default sample
            try:
                with open(base / "search_laptop.json", "r") as f:
                    return json.load(f)
            except Exception:
                return []

    def load_product_sample(asin: str):
        # try mapped sample by asin
        path = base / f"product_{asin}.json"
        try:
            with open(path, "r") as f:
                return json.load(f)
        except Exception:
            # generic sample
            return {
                "asin": asin,
                "title": "Sample Product",
                "price": "$99.99",
                "rating": 4.2,
                "reviews_count": 321,
                "images": [
                    "https://via.placeholder.com/600x400",
                    "https://via.placeholder.com/400x400"
                ],
                "features": [
                    "Sample feature A",
                    "Sample feature B"
                ],
                "description": "This is a sample product description used in demo mode.",
            }

    return {"load_search_sample": load_search_sample, "load_product_sample": load_product_sample}


# Simple in-memory token-bucket rate limiter per process
_RATE_LIMIT_LAST = 0.0
_RATE_LIMIT_MIN_INTERVAL = float(os.getenv("MIN_REQUEST_INTERVAL_SEC", "3.0"))


def rate_limit():
    global _RATE_LIMIT_LAST
    now = time.time()
    elapsed = now - _RATE_LIMIT_LAST
    if elapsed < _RATE_LIMIT_MIN_INTERVAL:
        time.sleep(_RATE_LIMIT_MIN_INTERVAL - elapsed)
    _RATE_LIMIT_LAST = time.time()
    return True
