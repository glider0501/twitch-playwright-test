from __future__ import annotations

from pathlib import Path

from pages.base_page import BasePage


class StreamerPage(BasePage):
    """Twitch Streamer page interactions."""

    def capture_stream_screenshot(self, path: Path) -> None:
        self.wait_for_placeholders_disappear()
        self.wait_for_articles()
        self.screenshot(path)

    def wait_for_articles(self, min_articles: int = 1):
        articles = self.page.locator("article")

        articles.nth(min_articles - 1).wait_for(state="visible")