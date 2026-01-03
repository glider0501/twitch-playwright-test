from __future__ import annotations

from abc import ABC
from pathlib import Path

from loguru import logger
from playwright.sync_api import Page, TimeoutError as PlaywrightTimeoutError, expect

from utlis.page_utlis import dismiss_consent_banner


class BasePage(ABC):
    """Base Page Abstract Class page interactions."""

    def __init__(self, page: Page) -> None:
        self.page = page

    def goto(self, url: str) -> None:
        logger.info(f"Navigating to {url}")
        self.page.goto(url, wait_until="networkidle")
        dismiss_consent_banner(self.page)

    def click(self, selector: str, timeout: int = 10_000) -> None:
        logger.debug(f"Clicking {selector}")
        try:
            self.page.locator(selector).click(timeout=timeout)
        except PlaywrightTimeoutError:
            logger.error(f"Timeout clicking {selector}")
            raise

    def fill(self, selector: str, value: str, timeout: int = 10_000) -> None:
        logger.debug(f"Filling {selector} with '{value}'")
        loc = self.page.locator(selector)
        loc.wait_for(timeout=timeout, state="visible")
        loc.fill(value)

    def scroll_down(self, times: int = 1) -> None:
        for i in range(times):
            logger.debug(f"Scrolling down ({i + 1}/{times})")
            self.page.keyboard.press("PageDown")
            self.page.wait_for_timeout(1500)

    def wait_for_visible(self, selector: str, timeout: int = 15_000) -> None:
        self.page.locator(selector).wait_for(state="visible", timeout=timeout)

    def screenshot(self, path: Path, full_page: bool = True) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        logger.info(f"Taking screenshot: {path}")
        self.page.screenshot(path=str(path), full_page=full_page)


    def wait_for_placeholders_disappear(self, timeout: int = 30_000) -> None:
        """Wait for all tw-placeholder elements to disappear."""
        placeholders = self.page.locator("[class*='tw-placeholder'], [class*='placeholder']")
        placeholders.nth(0).wait_for(state="visible", timeout=timeout)
        expect(placeholders).to_have_count(0, timeout=10_000)


