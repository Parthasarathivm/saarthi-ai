
import ipaddress
import socket
from urllib.parse import urlparse

from playwright.async_api import async_playwright


class BrowserManager:
    def __init__(self):
        self.playwright = None
        self.browser = None
        self.page = None

    @staticmethod
    def validate_url(url: str):
        parsed = urlparse(url)

        if parsed.scheme not in ("http", "https"):
            raise ValueError("Only HTTP and HTTPS URLs are allowed")

        if not parsed.hostname or parsed.username or parsed.password:
            raise ValueError("Invalid website URL")

        hostname = parsed.hostname.lower()

        if hostname == "localhost" or hostname.endswith(".local"):
            raise ValueError("Local network addresses are blocked")

        try:
            addresses = socket.getaddrinfo(hostname, None)
        except socket.gaierror:
            raise ValueError("Website address could not be resolved")

        for address in addresses:
            ip = ipaddress.ip_address(address[4][0])

            if not ip.is_global:
                raise ValueError(
                    "Private or local network addresses are blocked"
                )

        return url

    def is_ready(self):
        return (
            self.browser is not None
            and self.browser.is_connected()
            and self.page is not None
            and not self.page.is_closed()
        )

    async def start(self):
        # Reuse the browser only if it is genuinely still available.
        if self.is_ready():
            return

        # Clean up any stale or partially initialized browser.
        await self.close()

        self.playwright = await async_playwright().start()

        try:
            self.browser = await self.playwright.chromium.launch(
                headless=False,
                timeout=30000
            )

            self.page = await self.browser.new_page(
                viewport={
                    "width": 1280,
                    "height": 800
                }
            )

            print("[Browser] Chromium started successfully")

        except Exception:
            print("[Browser] Chromium startup failed")

            await self.close()
            raise

    async def open_url(self, url: str):
        self.validate_url(url)

        if not self.is_ready():
            await self.start()

        if not self.is_ready():
            raise RuntimeError(
                "Browser failed to initialize correctly"
            )

        await self.page.goto(
            url,
            wait_until="domcontentloaded",
            timeout=30000
        )

        return {
            "success": True,
            "url": self.page.url,
            "title": await self.page.title()
        }

    async def close(self):
        browser = self.browser
        playwright = self.playwright

        # Reset references first so stale objects aren't reused.
        self.browser = None
        self.page = None
        self.playwright = None

        if browser:
            try:
                if browser.is_connected():
                    await browser.close()
            except Exception as error:
                print("[Browser] Browser cleanup warning:", error)

        if playwright:
            try:
                await playwright.stop()
            except Exception as error:
                print("[Browser] Playwright cleanup warning:", error)

        print("[Browser] Cleanup completed")


browser_manager = BrowserManager()
