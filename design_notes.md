# Design Notes

## Static vs JS Fallback
Static scraping is attempted first using httpx and BeautifulSoup.
If extracted text is below 200 characters, Playwright is used.

## Wait Strategy for JS
- Network idle
- Fixed waits after scroll

## Click & Scroll Strategy
Infinite scroll implemented with mouse wheel (3 scrolls).

## Section Grouping & Labels
DOM landmarks and headings used.
Fallback label derived from first 6 words.

## Noise Filtering & Truncation
Raw HTML truncated to 1000 characters.
