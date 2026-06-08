# Setup

## Python Environment

Create and install dependencies from `pyproject.toml`:

```bash
uv venv
uv sync
```

Run the app:

```bash
uv run app.py
```

Open:

```text
http://localhost:7860
```

## Local Model Setup

Install and run Ollama separately:

```bash
ollama pull llama3.1:8b-instruct
ollama serve
```

Override the model if needed:

```bash
export UNITAB_OLLAMA_MODEL=qwen2.5:14b-instruct
export UNITAB_OLLAMA_URL=http://localhost:11434
```

Then restart the Gradio app.

Recommended compatible models:

- `llama3.1:8b-instruct`
- `qwen2.5:14b-instruct`
- `qwen2.5:32b-instruct`

All recommended models are within the `<= 32B` hackathon target.

## Quality Checks

Run the same checks used by CI:

```bash
uv run ruff format --check .
uv run ty check app.py src tests
uv run pytest
```

Use Ruff to format locally:

```bash
uv run ruff format .
```
