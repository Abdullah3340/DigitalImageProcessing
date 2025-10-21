import os
from fastapi import APIRouter, Query, Depends
from pydantic import BaseModel, Field
from typing import List, Optional

from .scraper.search import scrape_search_results
from .scraper.product import scrape_product_details
from .deps import use_cache, sample_data_loader, FALLBACK_MODE, rate_limit
from fastapi.responses import StreamingResponse
import csv
from io import StringIO

router = APIRouter()


class SearchItem(BaseModel):
    asin: str
    title: str
    price: Optional[str] = None
    rating: Optional[float] = None
    reviews_count: Optional[int] = None
    image: Optional[str] = None
    url: Optional[str] = None


class ProductDetails(BaseModel):
    asin: str
    title: str
    price: Optional[str] = None
    rating: Optional[float] = None
    reviews_count: Optional[int] = None
    images: List[str] = Field(default_factory=list)
    features: List[str] = Field(default_factory=list)
    description: Optional[str] = None


@router.get("/health")
async def health():
    return {"status": "ok"}


@router.get("/search", response_model=List[SearchItem])
async def search(
    q: str = Query(..., description="Search query"),
    page: int = 1,
    cache=Depends(use_cache),
    samples=Depends(sample_data_loader),
):
    # Rate limit to avoid being blocked
    rate_limit()
    # Cache first
    cached = cache["get_search"](q, page)
    if cached:
        return cached

    # Fallback mode for demo environments
    if FALLBACK_MODE:
        data = samples["load_search_sample"](q)
        cache["set_search"](q, page, data)
        return data

    data = await scrape_search_results(q, page)
    cache["set_search"](q, page, data)
    return data


@router.get("/product/{asin}", response_model=ProductDetails)
async def product(asin: str, cache=Depends(use_cache), samples=Depends(sample_data_loader)):
    rate_limit()
    cached = cache["get_product"](asin)
    if cached:
        return cached
    if FALLBACK_MODE:
        data = samples["load_product_sample"](asin)
        cache["set_product"](asin, data)
        return data
    data = await scrape_product_details(asin)
    cache["set_product"](asin, data)
    return data


@router.get("/export/csv")
async def export_csv(q: str = Query(...), page: int = 1, cache=Depends(use_cache)):
    data = cache["get_search"](q, page)
    if not data:
        data = await scrape_search_results(q, page)
        cache["set_search"](q, page, data)

    def generate():
        output = StringIO()
        writer = csv.DictWriter(
            output, fieldnames=["asin", "title", "price", "rating", "reviews_count", "image", "url"]
        )
        writer.writeheader()
        for row in data:
            writer.writerow(row)
        yield output.getvalue()

    headers = {"Content-Disposition": f"attachment; filename=amazon_{q}_page{page}.csv"}
    return StreamingResponse(generate(), media_type="text/csv", headers=headers)
