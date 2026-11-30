from browser.browser_manager import browser_manager


async def observe_page():
    if not browser_manager.is_ready():
        raise RuntimeError("Browser is not open. Call open_url first.")

    return await browser_manager.page.evaluate("""
    () => {
        const visible = (el) => {
            const rect = el.getBoundingClientRect();
            const style = window.getComputedStyle(el);
            return rect.width > 0 && rect.height > 0 &&
                style.display !== "none" && style.visibility !== "hidden";
        };

        const clickable = Array.from(
            document.querySelectorAll('a, button, [role="button"]')
        ).filter(visible).slice(0, 60).map((el, index) => {
            el.setAttribute("data-wt-click-index", index);
            return {
                index,
                tag: el.tagName.toLowerCase(),
                text: (el.innerText || el.getAttribute("aria-label") ||
                    el.getAttribute("title") || "").trim().slice(0, 120),
                href: el.tagName === "A" ? el.href : null,
                type: el.getAttribute("type") || ""
            };
        });

        const fields = Array.from(
            document.querySelectorAll(
                'input:not([type="hidden"]), textarea, select'
            )
        ).filter(visible).slice(0, 40).map((el, index) => {
            el.setAttribute("data-wt-field-index", index);
            const fieldType = (el.type || el.tagName.toLowerCase()).toLowerCase();
            const safeValue = fieldType === "password" ? null : el.value;
            return {
                index,
                tag: el.tagName.toLowerCase(),
                type: fieldType,
                name: el.name || "",
                placeholder: el.placeholder || "",
                label: el.labels?.[0]?.innerText || "",
                ariaLabel: el.getAttribute("aria-label") || "",
                value: safeValue,
                checked: ["checkbox", "radio"].includes(fieldType)
                    ? Boolean(el.checked) : null,
                options: el.tagName === "SELECT"
                    ? Array.from(el.options).map(o => ({
                        label: o.label,
                        value: o.value,
                        selected: o.selected
                    })).slice(0, 30)
                    : [],
                disabled: el.disabled,
                readonly: el.readOnly || false
            };
        });

        return {
            title: document.title,
            url: window.location.href,
            pageText: document.body
                ? document.body.innerText.slice(0, 6000) : "",
            clickable,
            fields
        };
    }
    """)
