from __future__ import annotations

import gradio as gr

from src.llm import OLLAMA_MODEL, explain_term, summarize_paper
from src.pdf_tools import active_text, empty_viewer, load_uploaded_papers


APP_TITLE = "UniTab Paper"


CSS = """
:root {
  --unitab-ink: #18202a;
  --unitab-muted: #657181;
  --unitab-line: #d8dee8;
  --unitab-soft: #f6f7f9;
  --unitab-panel: #ffffff;
  --unitab-accent: #0f766e;
  --unitab-accent-2: #b45309;
}

.gradio-container {
  max-width: 100% !important;
  color: var(--unitab-ink);
  background:
    linear-gradient(180deg, #fbfbfc 0%, #eef2f5 100%);
  font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
}

#app-shell {
  min-height: 100vh;
}

#topbar {
  border-bottom: 1px solid var(--unitab-line);
  padding: 14px 22px 10px;
  background: rgba(255, 255, 255, 0.88);
}

#topbar h1 {
  margin: 0;
  font-size: 24px;
  line-height: 1.1;
  letter-spacing: 0;
}

#topbar p {
  margin: 4px 0 0;
  color: var(--unitab-muted);
  font-size: 13px;
}

#workspace {
  padding: 16px;
  gap: 14px;
}

#left-panel,
#right-panel {
  border: 1px solid var(--unitab-line);
  background: rgba(255, 255, 255, 0.94);
  border-radius: 8px;
  padding: 14px;
  min-height: 78vh;
}

#viewer-panel {
  border: 1px solid var(--unitab-line);
  background: #2b3037;
  border-radius: 8px;
  overflow: hidden;
  min-height: 78vh;
}

.panel-heading {
  font-size: 12px;
  font-weight: 700;
  color: var(--unitab-muted);
  text-transform: uppercase;
  letter-spacing: 0.08em;
  margin: 0 0 8px;
}

.status-box {
  border: 1px solid var(--unitab-line);
  border-radius: 8px;
  padding: 10px 12px;
  background: var(--unitab-soft);
  color: var(--unitab-muted);
  font-size: 13px;
}

.pdf-shell {
  height: 78vh;
  display: flex;
  flex-direction: column;
  background: #262b31;
}

.viewer-title {
  color: #f8fafc;
  border-bottom: 1px solid rgba(255,255,255,0.12);
  padding: 10px 14px;
  font-size: 13px;
  font-weight: 650;
}

.pdf-frame {
  width: 100%;
  flex: 1;
  border: 0;
  background: #f8fafc;
}

.empty-viewer {
  min-height: 78vh;
  display: grid;
  place-items: center;
  padding: 32px;
  color: #dbe4ed;
  text-align: center;
}

.empty-viewer h2 {
  font-size: 22px;
  margin: 0 0 8px;
  color: #ffffff;
}

.empty-viewer p {
  margin: 0 auto;
  max-width: 560px;
  color: #b9c4d0;
}

button.primary {
  background: var(--unitab-accent) !important;
  border-color: var(--unitab-accent) !important;
}

#model-note {
  color: var(--unitab-muted);
  font-size: 12px;
}
"""


def ingest_files(files: list[object] | None) -> tuple[dict, gr.Dropdown, str, str]:
    papers = load_uploaded_papers(files)
    names = list(papers.keys())

    if not names:
        return (
            {},
            gr.Dropdown(choices=[], value=None),
            empty_viewer(),
            "No PDFs loaded yet.",
        )

    selected = names[0]
    status = f"{len(names)} paper(s) loaded. Active: {selected}"
    return (
        papers,
        gr.Dropdown(choices=names, value=selected),
        papers[selected]["viewer_html"],
        status,
    )


def switch_paper(selected: str | None, papers: dict) -> tuple[str, str, str]:
    if not selected or selected not in papers:
        return empty_viewer(), "Select an uploaded paper.", ""

    text = active_text(papers, selected)
    pages_hint = text.count("[Page ")
    status = f"Active: {selected} | Extracted context: {len(text):,} characters"
    if pages_hint:
        status += f" across {pages_hint} page(s)"
    return papers[selected]["viewer_html"], status, ""


def run_dictionary(term: str, selected: str | None, papers: dict) -> str:
    return explain_term(term, active_text(papers, selected))


def run_summary(selected: str | None, papers: dict) -> str:
    return summarize_paper(active_text(papers, selected))


with gr.Blocks(title=APP_TITLE) as demo:
    papers_state = gr.State({})

    with gr.Column(elem_id="app-shell"):
        with gr.Row(elem_id="topbar"):
            gr.HTML(
                f"""
                <div>
                  <h1>{APP_TITLE}</h1>
                  <p>One-tab paper reading with local, contextual assistance. Model target: {OLLAMA_MODEL} (<=32B recommended).</p>
                </div>
                """
            )

        with gr.Row(elem_id="workspace", equal_height=True):
            with gr.Column(scale=2, min_width=260, elem_id="left-panel"):
                gr.HTML('<div class="panel-heading">Paper Manager</div>')
                uploader = gr.File(
                    label="Batch upload PDFs",
                    file_count="multiple",
                    file_types=[".pdf"],
                    height=160,
                )
                paper_picker = gr.Dropdown(
                    label="Active paper",
                    choices=[],
                    interactive=True,
                )
                load_status = gr.HTML('<div class="status-box">No PDFs loaded yet.</div>')
                gr.HTML(
                    """
                    <div id="model-note">
                      The workspace is session-local. Uploaded paper text is kept in Gradio state and sent only to your configured local model endpoint.
                    </div>
                    """
                )

            with gr.Column(scale=6, min_width=520, elem_id="viewer-panel"):
                viewer = gr.HTML(empty_viewer())

            with gr.Column(scale=3, min_width=320, elem_id="right-panel"):
                gr.HTML('<div class="panel-heading">AI Companion</div>')
                with gr.Tabs():
                    with gr.Tab("Smart Dictionary"):
                        term_input = gr.Textbox(
                            label="Word or phrase",
                            placeholder="e.g. attention, ablation, posterior collapse",
                            lines=2,
                        )
                        explain_button = gr.Button("Explain in paper context", variant="primary")
                        dictionary_output = gr.Markdown(
                            value="Select a paper and ask about a term.",
                            label="Context-aware explanation",
                        )

                    with gr.Tab("Flash Summary"):
                        summary_button = gr.Button("Generate flash summary", variant="primary")
                        summary_output = gr.Markdown(
                            value="Select a paper, then generate a compact TL;DR.",
                            label="Summary",
                        )

    uploader.change(
        ingest_files,
        inputs=[uploader],
        outputs=[papers_state, paper_picker, viewer, load_status],
    )
    paper_picker.change(
        switch_paper,
        inputs=[paper_picker, papers_state],
        outputs=[viewer, load_status, dictionary_output],
    )
    explain_button.click(
        run_dictionary,
        inputs=[term_input, paper_picker, papers_state],
        outputs=[dictionary_output],
    )
    summary_button.click(
        run_summary,
        inputs=[paper_picker, papers_state],
        outputs=[summary_output],
    )


if __name__ == "__main__":
    demo.queue(default_concurrency_limit=8).launch(
        server_name="0.0.0.0",
        server_port=7860,
        css=CSS,
        theme=gr.themes.Soft(),
    )
