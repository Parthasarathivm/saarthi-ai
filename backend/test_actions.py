
import asyncio

from browser.browser_manager import browser_manager
from browser.observer import observe_page
from browser.actions import type_text


async def main():
    try:
        await browser_manager.start()

        result = await browser_manager.open_url(
            "https://www.selenium.dev/selenium/web/web-form.html"
        )

        print("\nWEBSITE:")
        print(result)

        page_data = await observe_page()

        print("\nDETECTED FORM FIELDS:")

        for field in page_data["fields"]:
            print(field)

        # Fill the first detected field only if it is
        # a normal text input, not a password or file field.
        first_field = next(
            (
                field for field in page_data["fields"]
                if field["tag"] == "input"
                and field["type"] in ("text", "")
            ),
            None
        )

        if first_field:
            result = await type_text(
                first_field["index"],
                "WebTask AI Test"
            )

            print("\nFILL RESULT:")
            print(result)

            print(
                "Field value:",
                await browser_manager.page.locator(
                    f'[data-wt-field-index="{first_field["index"]}"]'
                ).input_value()
            )

        else:
            print("No suitable text field found.")

        print("\nTest completed.")

    except Exception as error:
        print("ERROR:", error)

    finally:
        await browser_manager.close()


if __name__ == "__main__":
    asyncio.run(main())
