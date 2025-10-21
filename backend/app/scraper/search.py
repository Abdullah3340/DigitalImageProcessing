import os
import asyncio
from typing import List, Optional
from playwright.async_api import async_playwright
from .amazon_utils import random_headers

AMAZON_BASE = os.getenv("AMAZON_BASE", "https://www.amazon.com")


async def _extract_search_items(page) -> List[dict]:
    # Amazon DOM changes often; these selectors are best-effort and resilient
    items = []
    elements = await page.query_selector_all('[data-component-type="s-search-result"]')
    for el in elements:
        asin = await el.get_attribute("data-asin")
        if not asin:
            continue
        title_el = await el.query_selector("h2 a.a-link-normal")
        title = await title_el.inner_text() if title_el else None
        url = await title_el.get_attribute("href") if title_el else None
        if url and url.startswith("/"):
            url = AMAZON_BASE + url
        price_whole = await el.query_selector("span.a-price-whole")
        price_fraction = await el.query_selector("span.a-price-fraction")
        price = None
        if price_whole:
            w = await price_whole.inner_text()
            f = await price_fraction.inner_text() if price_fraction else "00"
            price = f"${w}{f}"
        rating_el = await el.query_selector("i.a-icon-star-small span, i.a-icon-star span")
        rating_text = await rating_el.get_attribute("aria-label") if rating_el else None
        rating = None
        if rating_text:
            try:
                rating = float(rating_text.split(" ")[0])
            except Exception:
                rating = None
        reviews_el = await el.query_selector("span[aria-label$='ratings'], span[aria-label$='rating']")
        reviews_count = None
        if reviews_el:
            try:
                txt = await reviews_el.get_attribute("aria-label")
                reviews_count = int(txt.split(" ")[0].replace(",", "")) if txt else None
            except Exception:
                reviews_count = None
        img_el = await el.query_selector("img.s-image")
        img = await img_el.get_attribute("src") if img_el else None
        items.append({
            "asin": asin,
            "title": title or "",
            "price": price,
            "rating": rating,
            "reviews_count": reviews_count,
            "image": img,
            "url": url,
        })
    return items


async def scrape_search_results(query: str, page_num: int = 1) -> List[dict]:
    url = f"{AMAZON_BASE}/s?k={query.replace(' ', '+')}&page={page_num}"
    timeout_ms = int(os.getenv("SCRAPE_TIMEOUT_MS", "30000"))
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context(extra_http_headers=random_headers())
        page = await context.new_page()
        await page.goto(url, timeout=timeout_ms)
        # Wait for search results
        await page.wait_for_selector('[data-component-type="s-search-result"]', timeout=timeout_ms)
        items = await _extract_search_items(page)
        await browser.close()
        return items
