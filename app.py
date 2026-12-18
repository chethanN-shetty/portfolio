"""Optional FastAPI server for live Python hosting (e.g. Render or Hugging Face Spaces)."""

from dataclasses import asdict
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

from portfolio.data import PORTFOLIO
from portfolio.render import render_portfolio

ROOT = Path(__file__).resolve().parent

app = FastAPI(
    title=f"{PORTFOLIO.name} — Portfolio",
    description="Python-rendered portfolio with zero JavaScript.",
)
app.mount("/static", StaticFiles(directory=ROOT / "static"), name="static")


@app.get("/", response_class=HTMLResponse)
def home() -> str:
    """Serve the zero-JS HTML portfolio."""
    return render_portfolio(css_href="/static/styles.css", photo_href="/static/profile.jpg")


@app.get("/api/profile")
def api_profile() -> dict:
    """Expose structured portfolio metadata as JSON."""
    return asdict(PORTFOLIO)


@app.get("/health")
def health() -> dict[str, str]:
    """Health check endpoint for hosting providers."""
    return {"status": "ok"}
