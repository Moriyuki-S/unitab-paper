# Overview

## Purpose

UniTab Paper is a Gradio-based one-tab workspace for reading multiple English research papers.

The core product decision is intentional: the app does not translate the full paper. It keeps the PDF in English and uses a local/self-hosted small LLM only for targeted help:

- context-aware vocabulary explanations
- compact flash summaries
- paper switching without opening new browser tabs
- optional targeted translation assistance with a user-selected target language

This keeps academic terminology and formatting intact while reducing tab clutter and reading friction.

## Target User

The target user is a researcher or student who reads multiple English research papers daily and needs a focused workspace.

Pain points:

- opening many PDF tabs creates clutter and mental fatigue
- full-page machine translation damages formatting and academic terminology
- generic dictionary definitions are often wrong for scientific terms

## Hackathon Constraints

- UI framework: Gradio with `gr.Blocks`
- Model size target: `<= 32B` parameters
- Inference style: local or self-hosted, currently via Ollama API
- No OpenAI, Anthropic, or other proprietary hosted LLM dependency
- Target badges:
  - Polish Badge: custom CSS and dashboard layout
  - Off the Grid: local inference path
  - Llama Champion: compatible with Llama-family Ollama models
