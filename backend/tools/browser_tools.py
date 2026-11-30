
from browser.browser_manager import browser_manager
from browser.observer import observe_page

from browser.actions import (
    click_element,
    type_text,
    select_option,
    set_checked,
)


BROWSER_TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "open_url",
            "description": "Open a public HTTP or HTTPS website.",
            "parameters": {
                "type": "object",
                "properties": {
                    "url": {"type": "string"}
                },
                "required": ["url"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "observe_page",
            "description": (
                "Inspect the current webpage, visible controls "
                "and form fields. Use this before choosing indexes."
            ),
            "parameters": {
                "type": "object",
                "properties": {},
                "required": [],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "click_element",
            "description": (
                "Click a safe visible link or button. Never submit, "
                "pay, purchase, send, confirm, or delete."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "index": {"type": "integer"}
                },
                "required": ["index"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "type_text",
            "description": (
                "Fill an ordinary editable text field. "
                "Never use for passwords or sensitive information."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "index": {"type": "integer"},
                    "value": {"type": "string"},
                },
                "required": ["index", "value"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "select_option",
            "description": (
                "Choose a visible option in a dropdown "
                "using its label."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "index": {"type": "integer"},
                    "value": {"type": "string"},
                },
                "required": ["index", "value"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "set_checked",
            "description": (
                "Set a checkbox on or off, or select a radio button. "
                "Do not change unrelated controls."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "index": {"type": "integer"},
                    "checked": {"type": "boolean"},
                },
                "required": ["index", "checked"],
            },
        },
    },
]


def require_index(arguments):
    index = arguments.get("index")

    if isinstance(index, bool) or not isinstance(index, int):
        raise ValueError("index must be an integer.")

    return index


async def execute_tool(name: str, arguments: dict):
    try:
        if not isinstance(arguments, dict):
            raise ValueError(
                "Tool arguments must be a JSON object."
            )

        if name == "open_url":
            url = arguments.get("url")

            if not isinstance(url, str) or not url.strip():
                raise ValueError("A valid URL is required.")

            return await browser_manager.open_url(url.strip())

        if name == "observe_page":
            observation = await observe_page()

            return {
                "success": True,
                **observation,
            }

        if name == "click_element":
            index = require_index(arguments)

            return await click_element(index)

        if name == "type_text":
            index = require_index(arguments)
            value = arguments.get("value")

            if not isinstance(value, str):
                raise ValueError("value must be a string.")

            return await type_text(index, value)

        if name == "select_option":
            index = require_index(arguments)
            value = arguments.get("value")

            if not isinstance(value, str):
                raise ValueError("value must be a string.")

            return await select_option(index, value)

        if name == "set_checked":
            index = require_index(arguments)
            checked = arguments.get("checked")

            if not isinstance(checked, bool):
                raise ValueError(
                    "checked must be true or false."
                )

            return await set_checked(index, checked)

        return {
            "success": False,
            "error": f"Unknown tool: {name}",
        }

    except Exception as error:
        import traceback
        traceback.print_exc()

        return {
            "success": False,
            "error": f"{type(error).__name__}: {error}",
        }
