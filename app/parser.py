from bs4 import BeautifulSoup
from urllib.parse import urljoin
from datetime import datetime, timezone
import uuid


def parse_html(html: str, base_url: str):
    soup = BeautifulSoup(html, "lxml")

    # ---------- META ----------
    title = soup.title.string.strip() if soup.title else ""
    desc_tag = soup.find("meta", attrs={"name": "description"})
    description = desc_tag["content"] if desc_tag else ""

    html_tag = soup.find("html")
    language = html_tag.get("lang", "") if html_tag else ""

    canon = soup.find("link", rel="canonical")
    canonical = canon["href"] if canon else None

    sections = []

    landmarks = soup.find_all(["header", "nav", "main", "section", "footer"])
    if not landmarks:
        landmarks = [soup.body] if soup.body else []

    for i, sec in enumerate(landmarks):
        text = sec.get_text(" ", strip=True)
        if not text:
            continue

        headings = [h.get_text(strip=True) for h in sec.find_all(["h1", "h2", "h3"])]

        links = []
        for a in sec.find_all("a", href=True):
            links.append({
                "text": a.get_text(strip=True),
                "href": urljoin(base_url, a["href"])
            })

        images = []
        for img in sec.find_all("img", src=True):
            images.append({
                "src": urljoin(base_url, img["src"]),
                "alt": img.get("alt", "")
            })

        lists = []
        for ul in sec.find_all(["ul", "ol"]):
            items = [li.get_text(strip=True) for li in ul.find_all("li")]
            if items:
                lists.append(items)

        raw_html = str(sec)
        truncated = False
        if len(raw_html) > 1000:
            raw_html = raw_html[:1000]
            truncated = True

        label = headings[0] if headings else " ".join(text.split()[:6])

        sections.append({
            "id": f"section-{i}",
            "type": detect_type(sec.name),
            "label": label,
            "sourceUrl": base_url,
            "content": {
                "headings": headings,
                "text": text,
                "links": links,
                "images": images,
                "lists": lists,
                "tables": []
            },
            "rawHtml": raw_html,
            "truncated": truncated
        })

    return {
        "url": base_url,
        "scrapedAt": datetime.now(timezone.utc).isoformat(),
        "meta": {
            "title": title,
            "description": description,
            "language": language,
            "canonical": canonical
        },
        "sections": sections or [empty_section(base_url)]
    }


def detect_type(tag):
    return {
        "header": "hero",
        "nav": "nav",
        "footer": "footer",
        "section": "section",
        "main": "section"
    }.get(tag, "unknown")


def empty_section(url):
    return {
        "id": "fallback-0",
        "type": "unknown",
        "label": "Content",
        "sourceUrl": url,
        "content": {
            "headings": [],
            "text": "",
            "links": [],
            "images": [],
            "lists": [],
            "tables": []
        },
        "rawHtml": "",
        "truncated": False
    }
