from __future__ import annotations

import base64
import html
from pathlib import Path
from tempfile import NamedTemporaryFile
from typing import Any

from pypdf import PdfReader


MAX_CONTEXT_CHARS = 36_000


def load_uploaded_papers(files: list[Any] | None) -> dict[str, dict[str, str]]:
    """Extract per-session paper metadata from Gradio file objects."""
    papers: dict[str, dict[str, str]] = {}
    for file_obj in files or []:
        path = Path(getattr(file_obj, "path", file_obj))
        if not path.exists() or path.suffix.lower() != ".pdf":
            continue

        display_name = path.name
        text = extract_pdf_text(path)
        papers[display_name] = {
            "path": str(path),
            "text": text,
            "viewer_html": build_pdf_viewer(path),
        }

    return papers


def extract_pdf_text(path: Path) -> str:
    reader = PdfReader(str(path))
    pages: list[str] = []
    for index, page in enumerate(reader.pages, start=1):
        page_text = page.extract_text() or ""
        page_text = " ".join(page_text.split())
        if page_text:
            pages.append(f"[Page {index}] {page_text}")

    text = "\n\n".join(pages).strip()
    if len(text) > MAX_CONTEXT_CHARS:
        text = text[:MAX_CONTEXT_CHARS] + "\n\n[Context truncated for local inference.]"
    return text


def build_pdf_viewer(path: Path) -> str:
    encoded = base64.b64encode(path.read_bytes()).decode("ascii")
    title = html.escape(path.name)
    src = f"data:application/pdf;base64,{encoded}"
    return f"""
    <div class="pdf-shell">
      <div class="viewer-title">{title}</div>
      <iframe title="{title}" src="{src}" class="pdf-frame"></iframe>
    </div>
    """


def empty_viewer() -> str:
    return """
    <div class="empty-viewer">
      <div>
        <h2>Upload PDFs to start a one-tab reading session.</h2>
        <p>Each paper stays in English. UniTab Paper adds focused vocabulary help and compact summaries only when you ask.</p>
      </div>
    </div>
    """


def active_text(papers: dict[str, dict[str, str]], selected: str | None) -> str:
    if not selected:
        return ""
    return papers.get(selected, {}).get("text", "")


def write_uploaded_copy(source_path: str) -> str:
    """Create a stable temporary copy if future export/download support is needed."""
    source = Path(source_path)
    with NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(source.read_bytes())
        return tmp.name
