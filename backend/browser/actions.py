
from browser.browser_manager import browser_manager


async def _get_indexed_field(index: int):
    if not browser_manager.is_ready():
        raise RuntimeError(
            "Browser is not open. Open a website first."
        )

    if isinstance(index, bool) or not isinstance(index, int):
        raise ValueError("Field index must be an integer.")

    if not 0 <= index < 40:
        raise ValueError("Invalid field index.")

    field = browser_manager.page.locator(
        f'[data-wt-field-index="{index}"]'
    )

    if await field.count() != 1:
        raise ValueError(
            "Field not found. Observe the page again."
        )

    return field


async def click_element(index: int):
    if not browser_manager.is_ready():
        raise RuntimeError(
            "Browser is not open. Open a website first."
        )

    if isinstance(index, bool) or not isinstance(index, int):
        raise ValueError("Element index must be an integer.")

    if not 0 <= index < 60:
        raise ValueError("Invalid element index.")

    element = browser_manager.page.locator(
        f'[data-wt-click-index="{index}"]'
    )

    if await element.count() != 1:
        raise ValueError(
            "Element not found. Observe the page again."
        )

    details = await element.evaluate(
        """el => ({
            tag: el.tagName.toLowerCase(),
            type: (el.getAttribute("type") || "").toLowerCase(),
            text: (
                el.innerText ||
                el.getAttribute("value") ||
                el.getAttribute("aria-label") ||
                ""
            ).trim().toLowerCase(),
            hasForm: Boolean(el.form),
            isSubmit: el.type === "submit",
            hasFormAction: el.hasAttribute("formaction"),
            href: el.getAttribute("href") || ""
        })"""
    )

    blocked_words = (
        "submit",
        "send",
        "purchase",
        "buy now",
        "place order",
        "checkout",
        "confirm",
        "pay now",
        "delete account",
    )

    tag = details["tag"]
    element_type = details["type"]
    text = details["text"]

    is_form_submit = (
        details["hasForm"]
        and (
            details["isSubmit"]
            or (
                tag == "button"
                and element_type not in ("button", "reset")
            )
            or details["hasFormAction"]
        )
    )

    if (
        element_type == "submit"
        or is_form_submit
        or any(word in text for word in blocked_words)
    ):
        raise ValueError(
            "This action is blocked because it may submit "
            "or finalize an action."
        )

    href = details["href"].strip().lower()

    if href.startswith(("javascript:", "mailto:", "tel:")):
        raise ValueError(
            "This link type is not supported."
        )

    await element.click(timeout=10000)

    return {
        "success": True,
        "action": "clicked",
        "index": index,
    }


async def type_text(index: int, value: str):
    if not isinstance(value, str):
        raise ValueError("Text value must be a string.")

    if len(value) > 2000:
        raise ValueError("Text is too long.")

    field = await _get_indexed_field(index)

    field_type = (
        await field.get_attribute("type") or ""
    ).lower()

    tag = await field.evaluate(
        "(el) => el.tagName.toLowerCase()"
    )

    if field_type in ("password", "file", "hidden"):
        raise ValueError(
            "This field type is not supported."
        )

    if field_type in (
        "checkbox",
        "radio",
        "submit",
        "button",
        "reset",
        "image",
    ):
        raise ValueError(
            "Use the appropriate control action for this field."
        )

    if tag == "select":
        raise ValueError(
            "Use select_option for dropdown fields."
        )

    if await field.is_disabled():
        raise ValueError("This field is disabled.")

    if await field.get_attribute("readonly") is not None:
        raise ValueError("This field is read-only.")

    await field.fill(value, timeout=10000)

    actual_value = await field.input_value()

    return {
        "success": actual_value == value,
        "action": "typed",
        "index": index,
        "value": actual_value,
    }


async def select_option(index: int, value: str):
    if not isinstance(value, str) or not value:
        raise ValueError(
            "Select an option using its visible label."
        )

    field = await _get_indexed_field(index)

    tag = await field.evaluate(
        "(el) => el.tagName.toLowerCase()"
    )

    if tag != "select":
        raise ValueError(
            "The selected field is not a dropdown."
        )

    if await field.is_disabled():
        raise ValueError("This dropdown is disabled.")

    await field.select_option(
        label=value,
        timeout=10000,
    )

    selected = await field.locator(
        "option:checked"
    ).inner_text()

    selected = selected.strip()

    return {
        "success": selected == value or bool(selected),
        "action": "selected",
        "index": index,
        "value": selected,
    }


async def set_checked(index: int, checked: bool = True):
    if not isinstance(checked, bool):
        raise ValueError(
            "checked must be true or false."
        )

    field = await _get_indexed_field(index)

    field_type = (
        await field.get_attribute("type") or ""
    ).lower()

    if field_type not in ("checkbox", "radio"):
        raise ValueError(
            "This field is not a checkbox or radio button."
        )

    if field_type == "radio" and not checked:
        raise ValueError(
            "Radio buttons can only be selected."
        )

    if await field.is_disabled():
        raise ValueError("This control is disabled.")

    await field.set_checked(
        checked,
        timeout=10000,
    )

    actual = await field.is_checked()

    return {
        "success": actual == checked,
        "action": "checked" if checked else "unchecked",
        "index": index,
        "checked": actual,
    }
