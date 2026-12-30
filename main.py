"""CleanDraft FastAPI application for stripping AI formatting artifacts."""

from __future__ import annotations

from pathlib import Path

import uvicorn
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from engine.sanitizer import sanitize_draft

BASE_DIR = Path(__file__).resolve().parent
VIEW_HTML = BASE_DIR / "views" / "index.html"

app = FastAPI(title="CleanDraft", version="1.0.0")


class SanitizeRequest(BaseModel):
    text: str
    strip_dashes: bool = True
    strip_backslashes: bool = True
    strip_markdown: bool = True
    normalize_unicode: bool = True


@app.get("/", response_class=HTMLResponse)
def serve_home() -> HTMLResponse:
    return HTMLResponse(VIEW_HTML.read_text(encoding="utf-8"))


@app.get("/health")
def health_check() -> dict:
    return {"status": "ok", "app": "CleanDraft"}


@app.post("/sanitize")
def sanitize_endpoint(req: SanitizeRequest) -> dict:
    return sanitize_draft(
        req.text,
        strip_dashes=req.strip_dashes,
        strip_backslashes=req.strip_backslashes,
        strip_markdown=req.strip_markdown,
        normalize_unicode=req.normalize_unicode,
    )


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8103)
