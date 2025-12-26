from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from app.scraper import scrape_url

app = FastAPI()
templates = Jinja2Templates(directory="app/templates")


class ScrapeRequest(BaseModel):
    url: str


@app.get("/healthz")
def healthz():
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/scrape")
def scrape(req: ScrapeRequest):
    if not req.url.startswith("http"):
        return JSONResponse(
            status_code=400,
            content={"error": "Only http(s) URLs are allowed"}
        )

    result = scrape_url(req.url)
    return {"result": result}
