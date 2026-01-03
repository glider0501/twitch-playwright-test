from __future__ import annotations

from pathlib import Path

from playwright.sync_api import Page

from pages.base_page import BasePage
from utlis.page_utlis import click_random_class_ending


class SearchPage(BasePage):
    """Twitch Search page interactions."""

    _live_stream_cards = "[data-a-target*='stream-card']"

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self._search_results = ""
        self.page.wait_for_load_state("networkidle")

    def click_random_streamer(self):
        click_random_class_ending(self.page, "tw-image-avatar")

    def get_visible_streams_count(self) -> int:
        """Return count of visible stream cards."""
        return self.page.locator(self._live_stream_cards).count()

    def screenshot_streams(self, path: Path) -> None:
        """Screenshot search listing."""
        self.screenshot(path, full_page=True)

