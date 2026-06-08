# UniTab Paper

UniTab Paper is a Gradio one-tab research-paper workspace for the Build Small Hackathon Backyard AI Track.

It intentionally does not translate whole papers. The paper stays readable in English while a small local LLM provides contextual vocabulary help and concise paper summaries.

## Local Setup

```bash
uv sync
uv run python app.py
```

The app is configured for local/self-hosted inference through Ollama:

```bash
ollama pull llama3.1:8b-instruct
ollama serve
```

Optional environment variables:

```bash
export UNITAB_OLLAMA_URL=http://localhost:11434
export UNITAB_OLLAMA_MODEL=llama3.1:8b-instruct
```

Recommended local models are all within the hackathon's 32B-parameter limit, such as `llama3.1:8b-instruct`, `qwen2.5:14b-instruct`, or `qwen2.5:32b-instruct`.
