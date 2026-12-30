"""Deterministic AI formatting sanitizer for CleanDraft."""

from __future__ import annotations

import re
from typing import Any

ZERO_WIDTH_RE = re.compile(r"[\u200b\u200c\u200d\ufeff\u00ad]")
DASH_RE = re.compile(r"\s*(?:—|–|--)\s*")
BACKSLASH_RE = re.compile(r"\\+([`*_{}\[\]()#+\-.!~|])|\\+")
HEADING_RE = re.compile(r"^\s{0,3}#{1,6}\s+", re.MULTILINE)
HR_RE = re.compile(r"^\s*(?:---+|\*\*\*+|___+)\s*$", re.MULTILINE)
BOLD_RE = re.compile(r"\*\*(.+?)\*\*|__(.+?)__")
ITALIC_RE = re.compile(r"(?<!\*)\*(?!\s)(.+?)(?<!\s)\*(?!\*)")
BACKTICK_RE = re.compile(r"`([^`]+)`")
WORD_RE = re.compile(r"[A-Za-z0-9]+")


def sanitize_draft(
    raw_text: str,
    strip_dashes: bool = True,
    strip_backslashes: bool = True,
    strip_markdown: bool = True,
    normalize_unicode: bool = True,
) -> dict[str, Any]:
    text = raw_text or ""
    original_words = [w.lower() for w in WORD_RE.findall(text)]

    counts = {
        "dashes": 0,
        "backslashes": 0,
        "markdown": 0,
        "unicode": 0,
    }

    if normalize_unicode:
        text, n_zw = ZERO_WIDTH_RE.subn("", text)
        n_nb = text.count("\u00a0")
        text = text.replace("\u00a0", " ")
        curly = sum(text.count(ch) for ch in ("\u201c", "\u201d", "\u2018", "\u2019"))
        text = (
            text.replace("\u201c", '"')
            .replace("\u201d", '"')
            .replace("\u2018", "'")
            .replace("\u2019", "'")
        )
        counts["unicode"] = n_zw + n_nb + curly

    if strip_markdown:
        text, n_hr = HR_RE.subn("", text)
        text, n_h = HEADING_RE.subn("", text)
        text, n_b = BOLD_RE.subn(lambda m: m.group(1) or m.group(2) or "", text)
        text, n_i = ITALIC_RE.subn(r"\1", text)
        text, n_c = BACKTICK_RE.subn(r"\1", text)
        counts["markdown"] = n_hr + n_h + n_b + n_i + n_c

    if strip_backslashes:
        text, n_bs = BACKSLASH_RE.subn(lambda m: m.group(1) or "", text)
        counts["backslashes"] = n_bs

    if strip_dashes:
        text, n_d = DASH_RE.subn(", ", text)
        counts["dashes"] = n_d

    # Tidy spacing and duplicate punctuation
    text = re.sub(r"[ \t]{2,}", " ", text)
    text = re.sub(r"\s+([,.;:!?])", r"\1", text)
    text = re.sub(r"\n{3,}", "\n\n", text).strip()

    cleaned_words = [w.lower() for w in WORD_RE.findall(text)]
    if original_words:
        orig_set = set(original_words)
        clean_set = set(cleaned_words)
        retention = round((len(orig_set & clean_set) / len(orig_set)) * 100.0, 1)
    else:
        retention = 100.0

    total_removed = sum(counts.values())
    return {
        "cleaned_text": text,
        "counts": counts,
        "total_removed": total_removed,
        "word_retention_pct": retention,
    }
