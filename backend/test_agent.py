
import asyncio

from agent.controller import run_agent
from browser.browser_manager import browser_manager
from browser.observer import observe_page


# ==========================================
# CONFIGURATION
# Change these values whenever needed.
# ==========================================

WEBSITE_URL = (
    "https://www.selenium.dev/selenium/web/web-form.html"
)

TEST_VALUE = "WebTask AI Test"

TARGET_FIELD_NAME = "my-text"


# ==========================================
# AI TASK
# ==========================================

TASK = f"""
Open this website:
{WEBSITE_URL}

Inspect the form fields.

Find the normal editable text input field
named {TARGET_FIELD_NAME}.

Do not use:
- Password fields
- Disabled fields
- Readonly fields
- Hidden fields
- File inputs
- Checkboxes
- Radio buttons
- Select dropdowns

Fill the normal text input with:
{TEST_VALUE}

Then inspect the page again.

Verify that the field contains exactly:
{TEST_VALUE}

Do not submit the form.
Do not click the submit button.
"""


# ==========================================
# MAIN TEST FUNCTION
# ==========================================

async def main():

    print("=" * 50)
    print("       WEBTASK AI - AGENT TEST")
    print("=" * 50)

    print("\nWebsite:", WEBSITE_URL)
    print("Test value:", TEST_VALUE)

    try:

        # --------------------------------------
        # STEP 1: RUN AI AGENT
        # --------------------------------------

        print("\n[1] Starting AI Agent...\n")

        result = await run_agent(TASK)

        print("\n" + "=" * 50)
        print("              AGENT RESULT")
        print("=" * 50)

        print(result.get("message", "No response"))

        # --------------------------------------
        # STEP 2: SHOW TOOL LOG
        # --------------------------------------

        print("\n" + "=" * 50)
        print("              TOOL EXECUTION LOG")
        print("=" * 50)

        steps = result.get("steps", [])

        if steps:

            for step in steps:
                print(step)

        else:
            print("No tools were executed.")

        # --------------------------------------
        # STEP 3: VERIFY ACTUAL BROWSER VALUE
        # --------------------------------------

        print("\n" + "=" * 50)
        print("          BROWSER VERIFICATION")
        print("=" * 50)

        if not browser_manager.page:

            print("Verification: FAILED")
            print("Reason: Browser is not open.")

        else:

            observation = await observe_page()

            target_field = next(
                (
                    field
                    for field in observation.get("fields", [])
                    if field.get("name") == TARGET_FIELD_NAME
                ),
                None
            )

            if target_field is None:

                print("Verification: FAILED")
                print("Reason: Target field not found.")

            else:

                actual_value = target_field.get("value")

                print("Expected:", TEST_VALUE)
                print("Actual:  ", actual_value)

                if actual_value == TEST_VALUE:

                    print("\nVerification: SUCCESS")
                    print("The browser value matches the expected value.")

                else:

                    print("\nVerification: FAILED")
                    print("The browser value does not match.")

        # --------------------------------------
        # STEP 4: FINAL STATUS
        # --------------------------------------

        print("\n" + "=" * 50)
        print("              FINAL STATUS")
        print("=" * 50)

        if (
            browser_manager.page
            and target_field is not None
            and target_field.get("value") == TEST_VALUE
        ):
            print("WEBTASK AI TEST: SUCCESS")

        else:
            print("WEBTASK AI TEST: FAILED")

    except Exception as error:

        print("\n" + "=" * 50)
        print("              AGENT ERROR")
        print("=" * 50)

        print(type(error).__name__, ":", error)

    finally:

        # --------------------------------------
        # STEP 5: CLOSE BROWSER
        # --------------------------------------

        print("\nClosing browser...")

        await browser_manager.close()

        print("Browser closed.")
        print("\nWebTask AI test finished.")


# ==========================================
# RUN PROGRAM
# ==========================================

if __name__ == "__main__":

    asyncio.run(main())
