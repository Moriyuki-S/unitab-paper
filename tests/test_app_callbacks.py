import app


def test_switch_paper_returns_empty_viewer_for_missing_selection() -> None:
    viewer, status, dictionary = app.switch_paper(None, {})

    assert "Upload PDFs" in viewer
    assert status == "Select an uploaded paper."
    assert dictionary == ""


def test_switch_paper_updates_viewer_and_status() -> None:
    papers = {
        "paper.pdf": {
            "text": "[Page 1] intro\n\n[Page 2] method",
            "viewer_html": "<iframe></iframe>",
        }
    }

    viewer, status, dictionary = app.switch_paper("paper.pdf", papers)

    assert viewer == "<iframe></iframe>"
    assert "Active: paper.pdf" in status
    assert "2 page(s)" in status
    assert dictionary == ""


def test_run_dictionary_uses_active_text(monkeypatch) -> None:
    captured = {}

    def fake_explain(term: str, text: str) -> str:
        captured["term"] = term
        captured["text"] = text
        return "answer"

    monkeypatch.setattr(app, "explain_term", fake_explain)

    result = app.run_dictionary("ablation", "paper.pdf", {"paper.pdf": {"text": "context"}})

    assert result == "answer"
    assert captured == {"term": "ablation", "text": "context"}


def test_run_summary_uses_active_text(monkeypatch) -> None:
    captured = {}

    def fake_summary(text: str) -> str:
        captured["text"] = text
        return "summary"

    monkeypatch.setattr(app, "summarize_paper", fake_summary)

    result = app.run_summary("paper.pdf", {"paper.pdf": {"text": "context"}})

    assert result == "summary"
    assert captured == {"text": "context"}
