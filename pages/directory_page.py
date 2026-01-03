from __future__ import annotations

from loguru import logger
from playwright.sync_api import Page

from pages.base_page import BasePage
from pages.search_page import SearchPage


class DirectoryPage(BasePage):
    """Twitch Directory (/directory) page interactions."""

    _search_input = "input[data-a-target='tw-input']"

    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self._search_results = ""
        self.page.wait_for_load_state("networkidle")

    def search_for_game(self, game_name: str) -> None:
        """Search for games like 'StarCraft II' in Directory."""
        logger.info(f"Searching Directory for '{game_name}'")
        self.page.locator(self._search_input).fill(game_name)
        self.page.keyboard.press("Enter")
        self.click(self.search_result_link(game_name))
        SearchPage(self.page)

    @staticmethod
    def search_result_link(search_string):
        return f"a[href='/search?term={search_string.replace(' ','%20')}&type=channels']"
