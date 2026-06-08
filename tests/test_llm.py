import src.llm as llm


def test_explain_term_requires_term() -> None:
    assert (
        llm.explain_term("   ", "paper context") == "Enter a word or phrase from the active paper."
    )


def test_explain_term_requires_paper_context() -> None:
    assert "Upload and select a paper first" in llm.explain_term("attention", "")


def test_explain_term_builds_contextual_prompt(monkeypatch) -> None:
    captured = {}

    def fake_chat(system_prompt: str, user_prompt: str) -> str:
        captured["system"] = system_prompt
        captured["user"] = user_prompt
        return "contextual explanation"

    monkeypatch.setattr(llm, "ollama_chat", fake_chat)

    result = llm.explain_term("attention", "[Page 1] Transformers use attention.")

    assert result == "contextual explanation"
    assert "scientific field" in captured["user"]
    assert "attention" in captured["user"]
    assert "Do not translate the whole passage" in captured["system"]


def test_summarize_paper_requires_context() -> None:
    assert llm.summarize_paper("") == "Upload and select a paper first."


def test_summarize_paper_uses_flash_summary_prompt(monkeypatch) -> None:
    captured = {}

    def fake_chat(system_prompt: str, user_prompt: str) -> str:
        captured["system"] = system_prompt
        captured["user"] = user_prompt
        return "summary"

    monkeypatch.setattr(llm, "ollama_chat", fake_chat)

    assert llm.summarize_paper("[Page 1] This paper proposes a method.") == "summary"
    assert "TL;DR" in captured["system"]
    assert "Extracted paper text" in captured["user"]
