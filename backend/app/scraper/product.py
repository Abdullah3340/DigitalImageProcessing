import os
from typing import List
from playwright.async_api import async_playwright
from .amazon_utils import random_headers

AMAZON_BASE = os.getenv("AMAZON_BASE", "https://www.amazon.com")


async def scrape_product_details(asin: str) -> dict:
    url = f"{AMAZON_BASE}/dp/{asin}"
    timeout_ms = int(os.getenv("SCRAPE_TIMEOUT_MS", "30000"))
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context(extra_http_headers=random_headers())
        page = await context.new_page()
        await page.goto(url, timeout=timeout_ms)
        await page.wait_for_selector('#productTitle', timeout=timeout_ms)

        title_el = await page.query_selector('#productTitle')
        title = (await title_el.inner_text()).strip() if title_el else ""

        price_el = await page.query_selector('#corePrice_feature_div .a-offscreen, .a-price .a-offscreen')
        price = (await price_el.inner_text()).strip() if price_el else None

        rating_el = await page.query_selector('span[data-hook="rating-out-of-text"], i.a-icon-star span')
        rating_text = (await rating_el.inner_text()).strip() if rating_el else None
        rating = None
        if rating_text:
            try:
                rating = float(rating_text.split(" ")[0])
            except Exception:
                rating = None

        reviews_el = await page.query_selector('#acrCustomerReviewText')
        reviews_count = None
        if reviews_el:
            try:
                reviews_count = int((await reviews_el.inner_text()).split(" ")[0].replace(",", ""))
            except Exception:
                reviews_count = None

        image_els = await page.query_selector_all('#altImages img, #imgTagWrapperId img')
        images: List[str] = []
        for img in image_els:
            src = await img.get_attribute('src')
            if src and src not in images:
                images.append(src)

        feature_els = await page.query_selector_all('#feature-bullets li span.a-list-item')
        features: List[str] = []
        for f in feature_els:
            text = (await f.inner_text()).strip()
            if text:
                features.append(text)

        desc_el = await page.query_selector('#productDescription p')
        description = (await desc_el.inner_text()).strip() if desc_el else None

        return {
            "asin": asin,
            "title": title,
            "price": price,
            "rating": rating,
            "reviews_count": reviews_count,
            "images": images,
            "features": features,
            "description": description,
        }
