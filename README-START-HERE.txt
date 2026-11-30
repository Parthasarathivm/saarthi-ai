WEBTASK AI - WINDOWS QUICK START
================================

IMPORTANT: This is a source project. First-time setup needs internet access
and installs Python packages, Chromium, npm packages, and the local Ollama model.

STEP 1 - Install prerequisites (once)
- Python 3.11 or newer: https://www.python.org/downloads/
- Node.js LTS: https://nodejs.org/
- Ollama: https://ollama.com/download

During Python installation, enable "Add Python to PATH" if that option appears.

STEP 2 - First-time setup (once)
- Double-click SETUP-WINDOWS.bat
- Wait until it says SETUP COMPLETE.
- If Windows asks about network access, allow local/private network access only.

The setup downloads qwen3.5:2b through Ollama and installs Playwright Chromium.
The model download may take some time.

STEP 3 - Start the project
- Double-click START-WEBTASK.bat
- Two terminal windows will open.
- Wait for the backend to say it is running on http://127.0.0.1:8000
- Wait for Vite to show its Local URL (normally http://localhost:5173)
- Open http://localhost:5173 in your browser.

If the combined launcher does not work, start these separately:
- START-BACKEND.bat
- START-FRONTEND.bat

Useful links:
- Dashboard: http://localhost:5173
- Backend health: http://127.0.0.1:8000/health
- API docs: http://127.0.0.1:8000/docs

SAFE TEST TASK
Open https://www.selenium.dev/selenium/web/web-form.html
Find the text input and enter WebTask AI Phase 2 Test.
Verify the text was entered. Do not submit the form.

NOTES
- Keep both terminal windows open while using the dashboard.
- Ollama must be running locally. The Windows Ollama app normally starts its service.
- Do not use uvicorn --reload on this Windows setup.
- If Chromium cannot start, try closing other Chromium/Chrome windows and restart
  the backend. Do not disable Windows security controls.
- This MVP intentionally does not submit forms, enter passwords, or bypass CAPTCHA.
