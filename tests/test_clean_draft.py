"""Automated tests for CleanDraft."""

from __future__ import annotations

from fastapi.testclient import TestClient

from engine.sanitizer import sanitize_draft
from main import app


def test_strips_ai_artifacts_and_keeps_words() -> None:
    sample = "### Note\n**Good systems** — when tested — stay reliable\\! Avoid \\\\ clutter and “curly quotes”."
    res = sanitize_draft(sample)
    out = res["cleaned_text"]
    assert "—" not in out
    assert "\\" not in out
    assert "**" not in out
    assert "###" not in out
    assert "“" not in out
    assert "Good systems, when tested, stay reliable!" in out
    assert res["word_retention_pct"] == 100.0


def test_keeps_normal_hyphens() -> None:
    sample = "Real-time check for well-built software."
    res = sanitize_draft(sample)
    assert res["cleaned_text"] == sample
    assert res["counts"]["dashes"] == 0


def test_sanitize_endpoint() -> None:
    client = TestClient(app)
    res = client.post("/sanitize", json={"text": "**Hello** — world\\\\!"})
    assert res.status_code == 200
    assert res.json()["cleaned_text"] == "Hello, world!"
