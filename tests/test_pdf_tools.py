from pathlib import Path
from types import SimpleNamespace

from src.pdf_tools import active_text, build_pdf_viewer, empty_viewer, load_uploaded_papers


def test_active_text_returns_selected_paper_text() -> None:
    papers = {
        "a.pdf": {"text": "paper a"},
        "b.pdf": {"text": "paper b"},
    }

    assert active_text(papers, "b.pdf") == "paper b"


def test_active_text_handles_missing_selection() -> None:
    assert active_text({}, None) == ""
    assert active_text({}, "missing.pdf") == ""


def test_empty_viewer_contains_upload_prompt() -> None:
    html = empty_viewer()

    assert "Upload PDFs" in html
    assert "UniTab Paper" in html


def test_build_pdf_viewer_embeds_pdf_data_url_and_escapes_title(tmp_path: Path) -> None:
    pdf = tmp_path / "paper & notes.pdf"
    pdf.write_bytes(b"%PDF-1.4\n%%EOF")

    html = build_pdf_viewer(pdf)

    assert "data:application/pdf;base64," in html
    assert "paper &amp; notes.pdf" in html
    assert "<iframe" in html


def test_load_uploaded_papers_ignores_non_pdf_files(tmp_path: Path) -> None:
    note = tmp_path / "note.txt"
    note.write_text("not a pdf")

    assert load_uploaded_papers([SimpleNamespace(path=str(note))]) == {}
