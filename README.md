# WebTask AI

A local browser automation MVP using React, FastAPI, Ollama, and Playwright.

## Requirements

- Windows 10/11
- Python 3.11 or 3.12
- Node.js LTS and npm
- Ollama installed locally
- Ollama model: `qwen3.5:2b`

## 1. Start Ollama

Open PowerShell:

```powershell
ollama serve
```

If Ollama is already running as a background service, this terminal may report that the port is already in use; in that case leave the service running.

In another terminal, confirm the model is installed:

```powershell
ollama pull qwen3.5:2b
```

## 2. Install and start the backend

```powershell
cd path\to\webtask-ai\backend
py -3.12 -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python -m playwright install chromium
python -m uvicorn main:app
```

Do not use `--reload` on Windows if it causes Playwright subprocess launch problems.

Backend health check: http://127.0.0.1:8000/health  
API docs: http://127.0.0.1:8000/docs

## 3. Install and start the frontend

Open another PowerShell terminal:

```powershell
cd path\to\webtask-ai\frontend
npm install
npm run dev
```

Open the local URL Vite prints, normally http://localhost:5173.

## 4. Safe test task

```text
Open https://www.selenium.dev/selenium/web/web-form.html
Find the text input and enter WebTask AI Phase 2 Test.
Verify the text was entered.
Do not submit the form.
```

## Current MVP capabilities

- Natural-language task prompt using local Ollama.
- Playwright browser navigation and page observation.
- Text entry, dropdown selection, checkbox/radio selection, and safe clicks.
- Post-action verification by observing the page.
- Three frontend themes, dashboard, analytics, and browser-local history.

## Known limitation

The current `/run` endpoint returns the execution result after the agent finishes. The frontend therefore shows the execution timeline after completion, not true streamed per-step updates. True live progress requires a streaming endpoint (SSE or WebSocket) and frontend event handling.

See `SAFETY.md` for the project's safety boundaries.
