# Roadmap

## Current Limitations

- PDF viewer uses a browser iframe with base64 PDF data
- no thumbnail-based paper switching yet
- no persisted library across sessions
- extracted text quality depends on the PDF text layer
- no OCR for scanned PDFs
- no streaming model output yet
- no selected text assistance yet
- no section-aware summary yet
- no term history yet
- no model status indicator yet
- `PDF -> HTML` rendering mode is documented but not implemented yet
- target-language selection for translation assistance is documented but not implemented yet

## Suggested Next Steps

1. Add thumbnail-based paper switching using first-page PDF thumbnails.
2. Add page-aware extraction and show current-page context.
3. Add `PDF -> HTML` conversion for an HTML reading mode with selectable text regions.
4. Add selected text assistance for HTML reading mode.
5. Add section-aware summaries for current paper sections.
6. Add target-language selection for targeted translation assistance.
7. Add term history with replayable previous explanations.
8. Add a model status indicator for Ollama connectivity, configured model, and `<=32B` guidance.
9. Add optional summary caching per paper and section in session state.
10. Add OCR fallback for scanned PDFs.
11. Add tests for PDF extraction, thumbnail generation, HTML conversion, selected text context, section-aware summary, term history, model status, target-language handling, and prompt formatting.

## Verification Checklist

Before demoing:

- app starts with `uv run python app.py`
- multiple PDFs can be uploaded
- thumbnail-based paper switcher changes the active PDF without opening a new browser tab
- Smart Dictionary returns a contextual academic explanation
- selected text assistance can explain, translate, or summarize selected text without full-paper translation
- section-aware summary returns compact output for the current section
- term history records and replays previously explained terms
- model status indicator shows Ollama connectivity and configured model
- Flash Summary returns compact TL;DR, methods, and contributions
- planned `PDF -> HTML` mode is clearly separated from embedded PDF mode
- planned translation assistance has an explicit target-language setting
- Ollama model used is `<= 32B` parameters
- UI remains usable on narrow and wide screens
