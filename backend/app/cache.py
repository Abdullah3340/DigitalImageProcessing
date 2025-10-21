import json
from datetime import datetime, timedelta
from typing import Optional
from sqlalchemy import select
from .db import SessionLocal
from .models import Base, SearchCache, ProductCache
from sqlalchemy import create_engine


CACHE_TTL_MINUTES = 60


def init_db() -> None:
    from .db import engine

    Base.metadata.create_all(bind=engine)


def get_cached_search(query: str, page: int) -> Optional[list]:
    session = SessionLocal()
    try:
        row = (
            session.query(SearchCache)
            .filter(SearchCache.query == query, SearchCache.page == page)
            .order_by(SearchCache.created_at.desc())
            .first()
        )
        if not row:
            return None
        if datetime.utcnow() - row.created_at > timedelta(minutes=CACHE_TTL_MINUTES):
            return None
        return json.loads(row.response_json)
    finally:
        session.close()


def set_cached_search(query: str, page: int, data: list) -> None:
    session = SessionLocal()
    try:
        row = SearchCache(query=query, page=page, response_json=json.dumps(data))
        session.add(row)
        session.commit()
    finally:
        session.close()


def get_cached_product(asin: str) -> Optional[dict]:
    session = SessionLocal()
    try:
        row = (
            session.query(ProductCache)
            .filter(ProductCache.asin == asin)
            .order_by(ProductCache.created_at.desc())
            .first()
        )
        if not row:
            return None
        if datetime.utcnow() - row.created_at > timedelta(minutes=CACHE_TTL_MINUTES):
            return None
        return json.loads(row.response_json)
    finally:
        session.close()


def set_cached_product(asin: str, data: dict) -> None:
    session = SessionLocal()
    try:
        row = ProductCache(asin=asin, response_json=json.dumps(data))
        session.add(row)
        session.commit()
    finally:
        session.close()
