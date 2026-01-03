"""The Twitch Tour test scenario"""

from __future__ import annotations

from datetime import datetime
from pathlib import Path

from pages.directory_page import DirectoryPage
from pages.search_page import SearchPage
from pages.streamer_page import StreamerPage
from pages.twitch_home_page import TwitchHomePage


def test_twitch_streamer_screenshot_mobile(
    twitch_home: TwitchHomePage,
    streamer_page: StreamerPage,
    directory_page: DirectoryPage,
    search_page: SearchPage,
    screenshots_dir: Path,
    ) -> None:
    # Step 1: Go to Twitch
    twitch_home.open()

    # # Step 2: Click search icon
    twitch_home.click_search_button()

    # # Step 3: Input StarCraft II
    directory_page.search_for_game(GAME)

    # Step 4: Scroll down 2 times
    search_page.scroll_down(times=2)

    # Step 5: Select one streamer
    search_page.click_random_streamer()

    # Step 6: On streamer page until loaded, take screenshot
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = screenshots_dir / f"twitch_{GAME.replace(' ', '_')}_{stamp}.png"
    streamer_page.capture_stream_screenshot(path)


GAME = "StarCraft II"
