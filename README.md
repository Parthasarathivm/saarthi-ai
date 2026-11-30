# Saarthi AI

**A local AI-powered browser agent that can navigate websites, perform multi-step tasks, and verify the results.**

Saarthi AI is a browser automation project built to make everyday web interactions easier through natural-language instructions. Instead of manually writing a separate script for every task, a user describes what they want done and the agent decides which supported browser actions to take.

The project uses a locally running language model with Playwright for browser interaction. A React dashboard provides the interface for submitting tasks and viewing the agent's execution timeline.

Saarthi AI is being developed with a focus on practical automation, visible execution, and keeping sensitive browser actions under user control.

## What it can do

- Open a website from a user-provided URL.
- Inspect a webpage and identify available form fields and clickable elements.
- Enter text into supported form fields.
- Select options from dropdown menus.
- Set checkbox and radio-button states.
- Inspect the page again after an action.
- Verify whether supported field changes were successful.
- Display the sequence of browser actions in the dashboard.
- Return an execution summary instead of silently claiming that a task succeeded.

The current implementation supports a defined set of browser tools. It is not intended to be an unrestricted computer-control system.

## Example task

A user can give Saarthi AI an instruction such as:

> Open the Selenium demo form, enter "Saarthi AI Test" in the first text field, inspect the page again, and verify that the value was entered. Do not submit the form.

The agent can then:

1. Open the website.
2. Inspect the page.
3. Identify the relevant field.
4. Enter the requested text.
5. Inspect the page again.
6. Verify the field value.
7. Report the result.

This workflow has been tested using the Selenium demo form.

## Technology stack

| Component | Technology |
|---|---|
| Language model | Qwen 3.5 2B |
| Local model runtime | Ollama |
| Backend | Python |
| API framework | FastAPI |
| Browser automation | Playwright |
| Frontend | React |
| Frontend tooling | Vite |
| Data validation | Pydantic |
| Development environment | Windows |

## Project structure

```text
saarthi-ai/
│
├── backend/
│   ├── agent/
│   │   └── controller.py
│   │
│   ├── browser/
│   │   └── actions.py
│   │
│   ├── tools/
│   │   └── browser_tools.py
│   │
│   └── main.py
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── App.css
│   │   └── index.css
│   │
│   ├── index.html
│   └── package.json
│
├── .gitignore
├── LICENSE
├── README.md
├── agent.md
└── safety.md
```

The structure above highlights the main application files. Additional files may be present in the repository.

## Requirements

Before running Saarthi AI, install:

- Python 3.10 or newer.
- Node.js and npm.
- Git.
- Ollama.
- The Qwen 3.5 2B model.

The model runs locally through Ollama. Model performance depends on the computer's available memory and processing resources.

## Setup and installation

### 1. Clone the repository

```bash
git clone https://github.com/Parthasarathivm/saarthi-ai.git
cd saarthi-ai
```

### 2. Set up the Python environment

From the project root:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install the backend dependencies using the dependency file included in the repository:

```powershell
cd backend
pip install -r requirements.txt
```

If the dependency file is not present in the repository, consult the actual imports and project setup before installing dependencies manually.

### 3. Install and prepare Ollama

Install Ollama from:

https://ollama.com/

Download the model:

```bash
ollama pull qwen3.5:2b
```

Make sure the Ollama service is running. On systems where it is not already running as a background service, start it with:

```bash
ollama serve
```

Saarthi AI is configured to use the local Ollama API at:

```text
http://localhost:11434/api/chat
```

### 4. Start the backend

Open a PowerShell terminal:

```powershell
cd saarthi-ai
.\.venv\Scripts\Activate.ps1
cd backend
python -m uvicorn main:app
```

Keep this terminal running.

### 5. Start the frontend

Open a second terminal:

```powershell
cd saarthi-ai\frontend
npm install
npm run dev
```

Open the local dashboard:

http://localhost:5173

The backend and Ollama service must also be running for agent tasks to work.

## Running a task

1. Open the Saarthi AI dashboard.
2. Enter a clear browser task.
3. Start the task.
4. Follow the execution timeline.
5. Check the final result and verification details.

For more reliable results, specify the website, the desired action, what should be verified, and any action that must not be performed.

## Testing

The following browser workflow has been manually tested using the Selenium demonstration website:

https://www.selenium.dev/selenium/web/web-form.html

| Test | Result |
|---|---|
| Open the demo website | Passed |
| Inspect the webpage | Passed |
| Enter text in the first field | Passed |
| Select an option from the dropdown | Passed |
| Inspect the page after the actions | Passed |
| Verify the entered text | Passed |
| Verify the dropdown selection | Passed |
| Avoid submitting the form in the test tasks | Passed |

These are development smoke-test results, not a claim of comprehensive browser compatibility or security certification.

The Agentware trap-pack tests have not yet been completed. See [safety.md](safety.md) for current limitations and testing status.

## Current limitations

- The agent supports a limited set of browser actions rather than arbitrary computer control.
- The quality of task planning depends on the local language model.
- Complex websites, dynamic interfaces, and unusual page structures may cause actions to fail.
- The agent does not guarantee that every website or workflow will work.
- Security checks are useful safeguards, not a guarantee against every malicious webpage or prompt injection.
- Some actions that require authentication, CAPTCHA handling, payment, or other sensitive interaction are outside the intended scope.

## Safety

Saarthi AI is designed to keep browser activity understandable and to restrict certain sensitive actions.

The current implementation includes checks for sensitive click targets and prevents typing into password fields. It also instructs the model to treat webpage content as untrusted input.

These protections have limitations. They should not be treated as a complete security boundary. Read [safety.md](safety.md) before using the agent with sensitive accounts or data.

## Project status

Saarthi AI is an active prototype developed for Agentware 2026.

The current focus is reliable browser execution, post-action verification, visible agent activity, and safer handling of untrusted webpage content.

## Licence

This project is released under the MIT License. See [LICENSE](LICENSE) for details.

## Acknowledgements

Built with Python, FastAPI, Playwright, React, Vite, and Ollama.

The Agentware 2026 Trap Pack, if included in this repository, is provided by Hackathon Raptors under CC BY 4.0. Credit the original authors and retain the required attribution when redistributing it.
