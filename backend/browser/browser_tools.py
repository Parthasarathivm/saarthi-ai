
import json

from browser.browser_manager import browser_manager
from browser.observer import observe_page
from browser.actions import click_element, type_text


# Tools exposed to the AI model
BROWSER_TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "open_url",
            "description": "Open a public HTTP or HTTPS website.",
            "parameters": {
                "type": "object",
                "properties": {
                    "url": {
                        "type": "string",
                        "description": "Website URL"
                    }
                },
                "required": ["url"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "observe_page",
            "description": "Inspect the current website and find its text, links, buttons and form fields.",
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "click_element",
            "description": "Click a visible link or button using its index from the latest page observation. Never use this to submit a form.",
            "parameters": {
                "type": "object",
                "properties": {
                    "index": {
                        "type": "integer",
                        "description": "Index of the clickable element"
                    }
                },
                "required": ["index"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "type_text",
            "description": "Fill a normal, editable text field using its index from the latest page observation. Never fill password or hidden fields.",
            "parameters": {
                "type": "object",
                "properties": {
                    "index": {
                        "type": "integer"
                    },
                    "value": {
                        "type": "string"
                    }
                },
                "required": ["index", "value"]
            }
        }
    }
]


async def execute_tool(name: str, arguments: dict):
    try:
        if name == "open_url":
            result = await browser_manager.open_url(
                arguments["url"]
            )

        elif name == "observe_page":
            observation = await observe_page()
            return{
                "success": True,
                 **observation
            }

        elif name == "click_element":
            result = await click_element(
                int(arguments["index"])
            )

        elif name == "type_text":
            result = await type_text(
                int(arguments["index"]),
                str(arguments["value"])
            )

        else:
            return {
                "success": False,
                "error": "Unknown tool"
            }

        return result

    except Exception as error:
        return {
            "success": False,
            "error": str(error)
        }
