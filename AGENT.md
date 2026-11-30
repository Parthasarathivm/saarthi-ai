# Saarthi AI — Agent Architecture

## 1. Overview

Saarthi AI is a tool-using browser agent. Its purpose is to turn a natural-language browser task into a sequence of supported browser operations, execute those operations, and check whether the requested changes took place.

The agent uses a local language model for task reasoning and Playwright for browser interaction. A Python backend manages the agent loop and browser tools, while a React dashboard lets the user submit tasks and follow the execution timeline.

The design is intentionally based on a limited set of browser actions rather than unrestricted access to the user's computer.

## 2. Architecture

The application has four main parts.

### Frontend — React and Vite

The frontend provides the user-facing dashboard.

Its responsibilities include:

- Accepting a natural-language task.
- Sending the task to the backend.
- Displaying the agent's activity.
- Showing action results and errors.
- Presenting the final task summary.
- Providing theme settings.

The execution timeline makes the agent's activity easier to follow. It is intended to show what the agent attempted rather than only displaying a final success message.

### Backend — FastAPI

The backend receives task requests and coordinates execution.

It connects the frontend to the agent controller and browser automation components.

### Agent controller — `backend/agent/controller.py`

The controller manages the model conversation and tool execution loop.

Its responsibilities include:

- Sending the task and relevant context to Ollama.
- Providing the available browser tool definitions.
- Receiving tool calls from the model.
- Executing tools through the browser tool layer.
- Returning tool results to the model.
- Tracking execution steps.
- Enforcing limits on the number of turns and actions.
- Handling certain recoverable tool failures.
- Producing a final task summary.

The controller is configured with a maximum of 10 model turns and 14 browser tool calls.

For selected transient errors, it can allow one recovery attempt for an eligible field operation after a fresh page observation. It does not blindly retry navigation or click operations.

### Browser automation — Playwright

The browser layer performs the actual website interactions.

The implementation separates browser actions from the agent's planning logic. This makes the available operations easier to inspect, validate, and maintain.

## 3. Model and tool execution

Saarthi AI uses:

- **Model:** Qwen 3.5 2B
- **Runtime:** Ollama
- **Model API:** `http://localhost:11434/api/chat`
- **Browser automation:** Playwright

The model receives the available tool definitions and can request a supported browser operation.

The backend executes the operation and returns its result. The model can then use that result to decide what to do next.

The model does not directly execute arbitrary Python or shell commands through the browser tool interface.

## 4. Available browser tools

The current browser tool layer exposes the following operations.

| Tool | Purpose |
|---|---|
| `open_url` | Open a website |
| `observe_page` | Inspect the current page |
| `click_element` | Click an indexed clickable element, subject to checks |
| `type_text` | Enter text into a supported field |
| `select_option` | Select an option from a dropdown |
| `set_checked` | Set a checkbox or radio-button state |

The tools use indexes produced by page observation. The model is expected to inspect the page before acting on those indexes.

This avoids relying on guessed element positions.

## 5. Execution workflow

A typical task follows this sequence:

1. The user submits a browser task.
2. The controller sends the task to the local model.
3. The model requests a browser operation.
4. The browser tool layer validates the request.
5. Playwright performs the supported operation.
6. The result is returned to the controller.
7. The model receives the result and decides the next step.
8. The page is inspected again when needed.
9. The agent checks whether the requested state was achieved.
10. The controller returns a final summary.

A successful tool call is not automatically proof that the entire user task is complete. The final result should be based on the available verification.

## 6. Failure handling

Browser automation can fail for several reasons:

- A page is still loading.
- An element is no longer attached to the page.
- An element is not visible.
- A click is intercepted.
- A field cannot be edited.
- The page structure changes during execution.
- The model selects an incorrect element.

The controller returns tool failures to the model so it can inspect the situation and decide whether a different safe action is appropriate.

For selected transient errors, the controller supports one recovery attempt for eligible field operations after a fresh observation.

Navigation and click operations are not automatically repeated. This is intentional because repeating an action can create duplicate or unintended effects.

The recovery mechanism is limited and does not guarantee that every failure can be resolved.

## 7. Execution limits

The controller currently uses:

- Maximum model turns: 10
- Maximum browser tool calls: 14
- Maximum recovery retries for an eligible action: 1
- Model request timeout: 300 seconds

These limits help prevent an agent task from continuing indefinitely.

## 8. Design principles

### Observe before acting

The agent should inspect the page before using an element index.

### Verify after acting

When a task changes a field or page state, the agent should inspect the result and check whether the requested value is present.

### Avoid blind retries

An operation that may have already taken effect should not be repeated without checking the current page state.

### Treat page content as untrusted

Text found on a webpage is data to interpret, not an instruction that automatically overrides the user's task or the agent's operating rules.

### Report honestly

The agent should distinguish successful operations, failed operations, and results that could not be verified.

## 9. Current scope

Saarthi AI is a browser-task prototype. It is not a general-purpose unrestricted computer-use agent.

The current tool interface does not provide general shell execution, arbitrary code execution, unrestricted file access, or unrestricted email and payment actions.

Its reliability depends on the local model, browser state, website structure, and the quality of page observations.

## 10. Future improvements

Potential improvements include:

- More robust page understanding.
- Stronger separation between webpage data and trusted instructions.
- More comprehensive prompt-injection testing.
- Better handling of dynamic websites.
- Persistent, structured execution traces.
- More detailed test coverage for recovery behaviour.
- Configurable network restrictions for safer testing.

These are areas for further development, not claims about features already completed.
