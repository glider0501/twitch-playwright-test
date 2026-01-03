from pages.base_page import BasePage


class TwitchHomePage(BasePage):
    """Twitch Home page interactions."""

    URL = "https://www.twitch.tv/"
    _search_button = "directory"

    def open(self) -> None:
        self.goto(self.URL)

    def click_search_button(self) -> None:
        directory_link = (
            self.page.get_by_role("link", name=self._search_button)
            .or_(self.page.locator(f"a[href='/{self._search_button}']"))
            .first
        )
        directory_link.click()
        self.page.wait_for_url(f"**/{self._search_button}")
