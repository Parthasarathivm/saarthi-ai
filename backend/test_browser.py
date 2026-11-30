
import asyncio

from browser.browser_manager import browser_manager
from browser.observer import observe_page


async def main():
    try:
        await browser_manager.start()

        result = await browser_manager.open_url(
            "https://example.com"
        )
        print("\nWEBSITE:")
        print(result)

        page_data = await observe_page()

        print("\nPAGE OBSERVATION:")
        print("Title:", page_data["title"])
        print("URL:", page_data["url"])
        print("Content:", page_data["pageText"][:1000])
        print("Buttons and links:", page_data["clickable"])
        print("Form fields:", page_data["fields"])

    except Exception as error:
        print("ERROR:", error)

    finally:
        await browser_manager.close()


if __name__ == "__main__":
    asyncio.run(main())
