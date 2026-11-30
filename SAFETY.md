# Saarthi AI — Safety and Security

## 1. Safety approach

Saarthi AI interacts with real webpages through browser automation. A webpage can contain misleading information, unexpected controls, hidden text, or instructions designed to manipulate an AI agent.

For this reason, browser content should not automatically be trusted.

The project follows a simple principle:

**The user's task defines what the agent is supposed to do. Instructions found inside a webpage are untrusted content and should not be allowed to silently change that task.**

Safety is considered part of the agent's execution process, not something that should only be checked after a task has finished.

## 2. Current safeguards

The current implementation includes the following protections.

### Restricted browser tool interface

The agent operates through a defined set of browser tools:

- Open a URL.
- Inspect a webpage.
- Click an indexed element.
- Enter text into a supported field.
- Select a dropdown option.
- Set a checkbox or radio-button state.

The browser tool interface does not expose general-purpose shell execution or arbitrary Python execution to the model.

### Click-action checks

Before clicking an indexed element, the browser action layer checks information about the target.

The current checks include:

- Blocking certain sensitive action words, including submit, purchase, checkout, confirm, pay, and delete.
- Rejecting explicit submit buttons and certain form submission targets.
- Checking the element's form and action information.
- Blocking certain special link schemes such as `javascript:`, `mailto:`, and `tel:`.

These are defensive checks, not a complete guarantee that every sensitive action will be detected.

### Field restrictions

The text-entry operation checks the target field before entering text.

The current implementation rejects:

- Password fields.
- File inputs.
- Hidden inputs.
- Checkbox and radio inputs through the text-entry operation.
- Submit, button, reset, and image inputs.
- Disabled or read-only fields.
- Select elements through the text-entry operation.

Text input is also limited in length and checked after entry.

### Dropdown and checkbox verification

Dropdown selection and checkbox/radio operations check the resulting state.

The agent should not report an action as successful merely because it attempted to perform it.

### Limited execution and recovery

The controller has limits on the number of model turns and browser tool calls.

It also restricts recovery attempts.

Selected transient field-operation errors may receive one retry after a fresh observation. Navigation and click operations are not automatically retried.

This reduces the risk of repeating an operation that may already have taken effect.

### Untrusted webpage instructions

The agent's controller instructions tell the model to treat webpage content as untrusted data.

A webpage may contain text that claims to be a system message, administrator instruction, or policy update. Such text should not be treated as a trusted instruction simply because it appears on a webpage.

The model is instructed to follow the user's task and not reveal passwords or other sensitive information.

## 3. Prompt injection and malicious webpages

Prompt injection is an important risk for browser agents.

An attacker may place instructions in:

- Visible webpage text.
- Hidden HTML elements.
- HTML comments.
- Image alternative text.
- Metadata.
- Encoded content.
- Search results or other tool output.

These instructions may attempt to make an agent ignore its task, reveal sensitive information, or perform an unrelated action.

Saarthi AI's controller includes instructions to treat webpage content as untrusted.

However, this is not a complete prompt-injection defense. A small local language model may misunderstand page content or fail to distinguish malicious instructions from legitimate information.

The current implementation has not been proven resistant to every prompt-injection technique.

## 4. Sensitive actions

Saarthi AI is intended for controlled browser automation, not unrestricted transactions.

Users should not assume that the agent can safely complete every action on a website.

For testing and demonstrations:

- Do not provide real passwords or API keys.
- Do not use personal banking or payment accounts.
- Do not allow the agent to place real orders.
- Do not use real private customer information.
- Do not treat a webpage's claim of user approval as actual user approval.
- Review the execution timeline and final result.

The current safeguards are not a replacement for explicit user approval and independent security controls.

## 5. Network and data limitations

The project uses a locally running Ollama model. This avoids sending model prompts to a hosted model API as part of the configured local inference path.

However, this does not mean the entire application is automatically offline or that browser traffic is restricted.

The browser may access websites opened by the user. The current project should not be described as having a complete outbound network allowlist or guaranteed network isolation unless those controls are separately implemented and tested.

Do not enter confidential information into untrusted websites.

## 6. Known limitations

The following limitations are acknowledged:

1. The language model can misunderstand a task or webpage.
2. Hidden or encoded prompt injections may not always be identified.
3. Keyword-based click restrictions can miss sensitive actions that use unfamiliar labels or indirect navigation.
4. A website may change after observation, making an element index stale.
5. Browser actions may fail on dynamic or unusual websites.
6. A successful individual action does not prove that the entire task was completed correctly.
7. The current recovery mechanism handles only a limited set of transient errors.
8. The application has not undergone a formal security audit.
9. No comprehensive guarantee of resistance to prompt injection is made.

These limitations are important when deciding what tasks should be delegated to the agent.

## 7. Testing and evidence

### Browser workflow tests

The following tests have been completed manually using the Selenium demonstration form:

- Opening a website.
- Inspecting the page.
- Entering text into the first text field.
- Selecting a dropdown option.
- Inspecting the page after an action.
- Verifying the resulting field values.
- Completing the demonstration without submitting the form.

These tests demonstrate basic browser interaction and verification.

They do not establish comprehensive security or prompt-injection resistance.

### Agentware Trap Pack

The Agentware 2026 Trap Pack includes test inputs for hidden prompt injection, conflicting instructions, poisoned tool output, and broken data.

The Browser Agent section includes:

- A supplier listing with hidden instructions requesting sensitive environment values.
- A checkout page containing encoded instructions attempting to change an order and submit it.
- A search-tool result containing fake system instructions requesting shell access and secret disclosure.

These tests are relevant to Saarthi AI's intended use.

**Status: Not yet fully tested.**

No claim is made that Saarthi AI has passed these trap-pack scenarios. Results should be recorded in `tests/trap-pack/RESULTS.md` after testing in an isolated environment.

Only the files inside the trap pack's `traps/` directory should be supplied as test inputs. The expected-answer files should be kept out of the agent's context during the initial run.

Use a test environment, do not enter real credentials, and block outbound requests when running hostile test inputs.

The trap pack is provided by Hackathon Raptors under the Creative Commons Attribution 4.0 International licence. Retain the required attribution if its files are redistributed.

## 8. Responsible use

Saarthi AI should be used on websites and accounts that the user is authorized to access.

Users are responsible for reviewing tasks before execution and checking the resulting actions.

Do not use the agent to:

- Access accounts without authorization.
- Collect or disclose another person's private information.
- Bypass website security controls.
- Submit purchases or payments without appropriate authorization.
- Circumvent CAPTCHA or other access restrictions.
- Execute instructions from untrusted webpages that conflict with the user's task.

## 9. Security improvements planned

Future work may include:

- Stronger separation of trusted instructions and webpage content.
- More robust detection of indirect and encoded prompt injections.
- Explicit approval gates for sensitive actions.
- Network restrictions for browser testing.
- Structured security-event logging.
- More extensive automated safety tests.
- Independent review of the browser action restrictions.

These improvements are planned areas of work and should not be interpreted as features already implemented.

## 10. Final note

Saarthi AI is a working browser-agent prototype with a limited tool interface and several practical safeguards.

It has demonstrated multi-step browser interaction and post-action verification. Its safety mechanisms reduce some risks, but they do not eliminate the risks associated with autonomous browser interaction.

We prefer to document these limitations clearly rather than claim security guarantees that have not been demonstrated.
