"""pytest-playwright POM fixtures."""

from pathlib import Path

import pytest
from playwright.sync_api import Page

from pages.directory_page import DirectoryPage
from pages.search_page import SearchPage
from pages.streamer_page import StreamerPage
from pages.twitch_home_page import TwitchHomePage

ARTIFACTS_DIR = Path("artifacts")
SCREENSHOTS_DIR = ARTIFACTS_DIR / "screenshots"

@pytest.fixture(scope="session", autouse=True)
def setup_artifact_dirs() -> None:
    SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)


@pytest.fixture(scope="function")
def twitch_home(page: Page) -> TwitchHomePage:
    return TwitchHomePage(page)

@pytest.fixture(scope="function")
def streamer_page(page: Page) -> StreamerPage:
    return StreamerPage(page)

@pytest.fixture(scope="function")
def directory_page(page: Page) -> DirectoryPage:
    return DirectoryPage(page)

@pytest.fixture(scope="function")
def search_page(page: Page) -> SearchPage:
    return SearchPage(page)

@pytest.fixture
def screenshots_dir() -> Path:
    return SCREENSHOTS_DIR
