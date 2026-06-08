# Features

## Upload PDFs

Component:

```python
uploader.change(...)
```

Flow:

1. user uploads one or more PDFs
2. `load_uploaded_papers()` extracts text and builds PDF viewer HTML
3. app stores paper data in `gr.State`
4. first paper becomes active

## Switch Active Paper

The active-paper switcher should become a thumbnail-based PDF tab/list instead of a plain dropdown when multiple papers are loaded.

Planned component shape:

```python
paper_tabs = gr.HTML(...)
```

Flow:

1. user uploads one or more PDFs
2. app generates a small thumbnail from the first page of each PDF
3. paper switcher displays each paper as a compact tab/list item with thumbnail, title, and active state
4. user selects a paper tab
5. center viewer updates to the selected PDF
6. active text context changes for AI actions
7. dictionary output is cleared

Design requirements:

- thumbnails should make papers visually distinguishable without taking space away from the main PDF
- the active paper should have a clear Material-inspired selected state
- long file names should be truncated cleanly
- thumbnail generation should be cached in session state after upload
- if thumbnail generation fails, fall back to a simple document icon and file name

## Smart Dictionary

Component:

```python
explain_button.click(...)
```

Flow:

1. user enters a difficult term or phrase
2. selected paper text is passed as context
3. Ollama receives the academic dictionary prompt
4. model returns a contextual explanation, not a generic definition

## Flash Summary

Component:

```python
summary_button.click(...)
```

Flow:

1. user clicks summary button
2. selected paper text is passed to Ollama
3. model returns exactly:
   - three-line TL;DR
   - methods bullets
   - contributions bullets

## PDF -> HTML Reading Mode

Planned component:

```python
html_reader = gr.HTML(...)
```

Planned flow:

1. user uploads a PDF
2. app extracts page text and converts each page into structured HTML
3. center viewer can switch between embedded PDF mode and HTML reading mode
4. HTML mode enables page-level context, selectable text spans, and future inline assistance

This mode should preserve the original English-first reading experience. It is not a full-document translation mode.

## Target-Language Translation Assistance

Planned behavior:

- user selects a target language for translation assistance, such as Japanese, Korean, Chinese, Spanish, or English glossing
- the selected language is stored in session-local state as `target_language`
- the app translates only requested words, phrases, or selected passages
- full-paper translation remains out of scope because it conflicts with the core product concept

## Selected Text Assistance

Planned behavior:

- user selects text in the future HTML reading mode
- selected text can be sent directly to Smart Dictionary, targeted translation, or section-aware summary
- the app should include nearby paper context, not only the selected words, so the model can preserve academic meaning
- assistance should be explicit and user-triggered; selecting text alone should not call the model
- selected text actions should not cover or interrupt the main PDF/HTML reading surface

Primary actions:

- explain selected term or phrase
- translate selected passage into the selected `target_language`
- summarize selected paragraph or local section
- add selected term to term history

## Section-Aware Summary

Planned behavior:

- app detects common paper sections such as Abstract, Introduction, Related Work, Method, Experiments, Results, Discussion, and Conclusion
- user can request a summary for the current section instead of the whole paper
- output should stay compact and should mention the section name when detected
- section summaries should be cached per paper and section in session state

This supports reading in English by explaining only the area the user is currently reading.

## Term History

Planned behavior:

- app records terms and phrases the user asked about during the session
- each history item stores the paper name, term, explanation, target language if used, and timestamp
- history should be visible in the AI companion panel as a compact list
- user can re-open a previous explanation without another model call
- history should be session-local by default to avoid cross-user leakage

Future extension:

- export session term history as Markdown for later review
- group terms by paper or research topic

## Model Status Indicator

Planned behavior:

- app displays local model connectivity and selected model near the top app bar or AI companion header
- status should show whether Ollama is reachable
- status should show the configured model name from `UNITAB_OLLAMA_MODEL`
- status should clearly indicate that recommended models must be `<= 32B`
- if the model is unavailable, AI action panels should show a concise setup hint instead of failing silently

Suggested states:

- `Connected`: Ollama is reachable and model responses are available
- `Disconnected`: Ollama endpoint is unavailable
- `Model unknown`: endpoint responds but configured model has not been verified
- `<=32B target`: informational badge for hackathon compliance

## Prompt Design Rules

Prompts must preserve the product concept:

- do not translate the entire paper
- when targeted translation is requested, respect the user-selected target language
- do not hallucinate claims, datasets, citations, or results
- prefer context-specific explanations over dictionary definitions
- keep output concise and scannable
- optimize for a researcher/student reading English papers
