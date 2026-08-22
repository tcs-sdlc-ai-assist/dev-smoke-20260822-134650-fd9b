"""Implement deterministic document extraction and overlapping chunking."""

from __future__ import annotations

import re
from dataclasses import dataclass


@dataclass(frozen=True)
class TextChunk:
    """Represent an extracted span with source offsets."""

    text: str
    offset_start: int
    offset_end: int
    token_count: int
    page: int | None = None


def extract_text(payload: bytes, mime: str) -> str:
    """Decode supported text-like uploads into normalized text.

    Args:
        payload: Raw uploaded bytes.
        mime: Client-provided media type.

    Returns:
        Decoded document content.

    Raises:
        ValueError: If the MIME type is unsupported.
    """
    if mime not in {"text/plain", "text/markdown", "text/html", "application/octet-stream"}:
        raise ValueError("Only text, Markdown, and HTML uploads are supported by the in-memory backend.")
    text = payload.decode("utf-8", errors="replace")
    if mime == "text/html":
        text = re.sub(r"<[^>]+>", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def chunk_text(text: str, max_tokens: int = 500, overlap: int = 50) -> list[TextChunk]:
    """Split text into deterministic overlapping whitespace-token chunks.

    Args:
        text: Normalized source text.
        max_tokens: Maximum tokens per chunk.
        overlap: Number of trailing tokens repeated in the next chunk.

    Returns:
        Ordered chunks retaining character offsets.

    Raises:
        ValueError: If chunk settings cannot make forward progress.
    """
    if max_tokens < 1 or overlap < 0 or overlap >= max_tokens:
        raise ValueError("max_tokens must be positive and overlap must be smaller than max_tokens.")
    tokens = list(re.finditer(r"\S+", text))
    chunks: list[TextChunk] = []
    step = max_tokens - overlap
    for start in range(0, len(tokens), step):
        group = tokens[start : start + max_tokens]
        if not group:
            break
        offset_start, offset_end = group[0].start(), group[-1].end()
        chunks.append(TextChunk(text[offset_start:offset_end], offset_start, offset_end, len(group)))
        if start + max_tokens >= len(tokens):
            break
    return chunks
