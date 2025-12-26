# Universal Website Scraper (Lyftr AI – Full-Stack Assignment)

This project is a **universal website scraper (MVP)** that extracts structured, section-aware JSON from both **static** and **JavaScript-rendered** websites.  
It also includes a simple frontend UI to input a URL, view parsed sections, and download the full JSON output.

---

## Tech Stack

- **Language:** Python 3.10+
- **Backend:** FastAPI
- **Static Scraping:** requests + BeautifulSoup
- **JS Rendering:** Playwright (Python)
- **Frontend:** Jinja2 + Vanilla HTML/CSS/JavaScript
- **Server:** Uvicorn

---

## How to Run

```bash
chmod +x run.sh
./run.sh

The following three URLs were used to test the scraper across different scenarios:

https://en.wikipedia.org/wiki/Artificial_intelligence

Primarily static content used to validate basic HTML scraping, section extraction, and metadata parsing.

https://vercel.com

JavaScript-rendered marketing website used to test Playwright-based JS rendering and fallback logic.

https://news.ycombinator.com/

Pagination-based website used to test navigation depth ≥ 3 and interaction handling.

This wording is: