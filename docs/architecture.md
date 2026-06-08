# Architecture

## Current Structure

The current implementation is intentionally small and is still close to a prototype shape.

```text
.
├── app.py
├── pyproject.toml
├── README.md
├── docs/
└── src/
    ├── __init__.py
    ├── llm.py
    └── pdf_tools.py
```

This is acceptable for the first working version, but it is too coarse once `PDF -> HTML`, target-language translation assistance, prompt variants, and richer UI state are added.

## Target Structure

The target structure should separate responsibilities by product layer and workflow.

```text
.
├── app.py
├── pyproject.toml
├── README.md
├── docs/
│   ├── architecture.md
│   ├── design.md
│   ├── development.md
│   ├── features.md
│   ├── overview.md
│   ├── roadmap.md
│   └── setup.md
├── src/
│   └── unitab_paper/
│       ├── __init__.py
│       ├── config.py
│       ├── app_state.py
│       ├── model_status.py
│       ├── ui/
│       │   ├── __init__.py
│       │   ├── layout.py
│       │   ├── paper_manager.py
│       │   ├── document_viewer.py
│       │   ├── ai_companion.py
│       │   ├── model_status_badge.py
│       │   └── styles.py
│       ├── events/
│       │   ├── __init__.py
│       │   ├── paper_events.py
│       │   ├── dictionary_events.py
│       │   ├── selection_events.py
│       │   ├── summary_events.py
│       │   └── history_events.py
│       ├── papers/
│       │   ├── __init__.py
│       │   ├── models.py
│       │   ├── pdf_loader.py
│       │   ├── text_extractor.py
│       │   ├── pdf_viewer.py
│       │   ├── thumbnailer.py
│       │   ├── html_renderer.py
│       │   ├── section_detector.py
│       │   └── selection_context.py
│       ├── ai/
│       │   ├── __init__.py
│       │   ├── client.py
│       │   ├── ollama_client.py
│       │   ├── prompts.py
│       │   ├── dictionary.py
│       │   ├── summary.py
│       │   ├── section_summary.py
│       │   └── translation.py
│       ├── history/
│       │   ├── __init__.py
│       │   └── term_history.py
│       └── utils/
│           ├── __init__.py
│           ├── text.py
│           ├── time.py
│           └── errors.py
└── tests/
    ├── test_pdf_text_extractor.py
    ├── test_html_renderer.py
    ├── test_section_detector.py
    ├── test_selection_context.py
    ├── test_term_history.py
    ├── test_model_status.py
    ├── test_prompts.py
    └── test_state.py
```

## Responsibility Boundaries

### `app.py`

Thin Gradio entrypoint.

Responsibilities:

- import the app builder from `unitab_paper.ui.layout`
- call `demo.queue(...).launch(...)`
- avoid business logic, prompt definitions, and PDF parsing

### `src/unitab_paper/config.py`

Runtime configuration.

Responsibilities:

- read environment variables such as `UNITAB_OLLAMA_URL` and `UNITAB_OLLAMA_MODEL`
- define model-size-compatible defaults
- centralize constants like context limits and server defaults

### `src/unitab_paper/app_state.py`

Session state schema and helpers.

Responsibilities:

- define the shape of paper session state
- provide helpers for active-paper lookup
- keep `html_pages`, selected text, `target_language`, section summaries, and term history session-local
- prevent global mutable state from leaking across users

### `src/unitab_paper/model_status.py`

Local model availability checks.

Responsibilities:

- check whether the configured Ollama endpoint is reachable
- expose the configured model name and status label
- provide user-facing setup hints when local inference is unavailable
- keep hackathon `<= 32B` model guidance visible without blocking startup

### `src/unitab_paper/ui/`

Gradio UI construction only.

Responsibilities:

- `layout.py`: compose the full `gr.Blocks` app
- `paper_manager.py`: upload controls and thumbnail-based active-paper switcher components
- `document_viewer.py`: embedded PDF and future HTML reader components
- `ai_companion.py`: Smart Dictionary, Flash Summary, selected text actions, term history, and future translation controls
- `model_status_badge.py`: compact local model status indicator
- `styles.py`: Material-inspired CSS and visual constants

UI modules should not call Ollama directly and should not parse PDFs directly.

### `src/unitab_paper/events/`

Gradio event handlers.

Responsibilities:

- translate UI events into domain calls
- keep component callback signatures readable
- return Gradio component updates
- isolate Gradio-specific event wiring from PDF and AI internals

Suggested split:

- `paper_events.py`: upload and active-paper switching
- `dictionary_events.py`: Smart Dictionary callbacks
- `selection_events.py`: selected text assistance callbacks
- `summary_events.py`: Flash Summary and section-aware summary callbacks
- `history_events.py`: term history display and replay callbacks

### `src/unitab_paper/papers/`

Paper ingestion and rendering.

Responsibilities:

- `models.py`: typed paper metadata and extracted document structures
- `pdf_loader.py`: normalize uploaded Gradio files into internal paper records
- `text_extractor.py`: extract text from PDFs with `pypdf`
- `pdf_viewer.py`: build embedded PDF viewer HTML
- `thumbnailer.py`: generate and cache first-page thumbnails for paper switching tabs/lists
- `html_renderer.py`: planned `PDF -> HTML` conversion for structured reading mode
- `section_detector.py`: detect common paper sections from extracted text or HTML blocks
- `selection_context.py`: expand selected text with nearby context for AI assistance

The `papers` package should not know about Ollama prompts or Gradio tab layout.

### `src/unitab_paper/ai/`

Local/self-hosted inference logic.

Responsibilities:

- `client.py`: interface for chat-style local inference clients
- `ollama_client.py`: Ollama `/api/chat` implementation
- `prompts.py`: shared system prompt templates and prompt formatting rules
- `dictionary.py`: context-aware vocabulary explanation use case
- `summary.py`: Flash Summary use case
- `section_summary.py`: section-aware summary use case
- `translation.py`: targeted translation assistance with explicit target language

AI modules should not read uploaded files directly and should receive extracted text, selected text, section text, or nearby context from callers.

### `src/unitab_paper/history/`

Session-local reading history.

Responsibilities:

- store terms and phrases explained during the current session
- associate terms with paper name, source text, explanation, target language, and timestamp
- support replaying previous explanations without another model call
- keep persistence optional so the default app remains privacy-preserving

### `src/unitab_paper/utils/`

Small cross-cutting helpers.

Responsibilities:

- text cleanup and truncation helpers
- user-facing error formatting
- minimal shared utilities that do not belong to a product layer

## State Management

The app uses `gr.State` to keep uploaded paper data per user session.

Target state shape:

```python
{
    "papers": {
        "paper-name.pdf": {
            "path": "...",
            "text": "...",
            "viewer_html": "...",
            "thumbnail_html": "...",
            "thumbnail_data_url": "...",
            "html_pages": ["..."],
            "sections": {
                "Introduction": "...",
                "Method": "..."
            },
            "section_summaries": {},
            "metadata": {
                "title": "...",
                "page_count": 12
            }
        }
    },
    "active_paper": "paper-name.pdf",
    "target_language": "Japanese",
    "selected_text": "...",
    "selected_context": "...",
    "model_status": {
        "endpoint": "http://localhost:11434",
        "model": "llama3.1:8b-instruct",
        "state": "connected"
    },
    "history": {
        "terms": [],
        "dictionary": [],
        "summaries": {}
    }
}
```

`thumbnail_html` and `thumbnail_data_url` are reserved for thumbnail-based paper switching. `html_pages` is reserved for the planned `PDF -> HTML` mode. `sections` and `section_summaries` support section-aware summaries. `selected_text` and `selected_context` support selected text assistance. `target_language` is reserved for targeted translation assistance and should be session-local, not global. `history.terms` supports term history.

This avoids cross-user state sharing and allows the dropdown to switch papers without reloading the browser tab.

## Migration Plan

1. Create `src/unitab_paper/` and move configuration constants into `config.py`.
2. Move PDF extraction and viewer helpers from `src/pdf_tools.py` into `papers/` modules.
3. Add first-page thumbnail generation in `papers/thumbnailer.py` and wire it into the paper switcher.
4. Move Ollama logic and prompts from `src/llm.py` into `ai/` modules.
5. Add model status checks and a compact status badge.
6. Add selected text context extraction for HTML reading mode.
7. Add section detection and section-aware summary callbacks.
8. Add session-local term history.
9. Extract Gradio layout sections from `app.py` into `ui/` modules.
10. Extract callbacks from `app.py` into `events/` modules.
11. Add tests around PDF extraction, thumbnail generation, selection context, section detection, term history, model status, prompt formatting, state helpers, and `PDF -> HTML` rendering.

The migration should preserve behavior after each step. Avoid moving everything at once unless tests are already in place.
