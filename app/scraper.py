import httpx
from datetime import datetime, timezone
from app.parser import parse_html
from playwright.sync_api import sync_playwright


def scrape_url(url: str):
    errors = []
    pages = [url]
    clicks = []
    scrolls = 0

    # ---------- STATIC SCRAPE ----------
    html = ""
    try:
        with httpx.Client(timeout=10) as client:
            resp = client.get(url)
            html = resp.text
    except Exception as e:
        errors.append({"message": str(e), "phase": "fetch"})

    result = parse_html(html, url)

    # ---------- HEURISTIC ----------
    if len(result["sections"][0]["content"]["text"]) < 200:
        # ---------- JS FALLBACK ----------
        try:
            with sync_playwright() as p:
                browser = p.chromium.launch(headless=True)
                page = browser.new_page()
                page.goto(url, timeout=15000)
                page.wait_for_load_state("networkidle")

                # Scroll 3 times
                for _ in range(3):
                    page.mouse.wheel(0, 3000)
                    page.wait_for_timeout(1500)
                    scrolls += 1

                html = page.content()
                browser.close()

                result = parse_html(html, url)
        except Exception as e:
            errors.append({"message": str(e), "phase": "render"})

    result["interactions"] = {
        "clicks": clicks,
        "scrolls": scrolls,
        "pages": pages
    }
    result["errors"] = errors
    return result
