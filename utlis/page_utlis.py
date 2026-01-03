"""
General Playwright utilities - reusable across all pages/tests.
"""

import random
from asyncio.log import logger

from playwright.sync_api import Page, expect


def click_random_class_ending(page: Page, class_ending: str, min_count: int = 1) -> int:
    """Find all elements with class ending → click random one."""

    selector = f"[class$='{class_ending}']"
    elements = page.locator(selector)

    count = elements.count()
    assert count >= min_count, f"Expected ≥{min_count} elements, found {count}"

    total = count
    idx = random.randint(0, total - 1)

    random_element = elements.nth(idx)
    random_element.scroll_into_view_if_needed()
    random_element.click()

    return idx

def dismiss_consent_banner(page: Page, accept_selector: str = "button[data-a-target='consent-banner-accept']") -> None:
    """Generic consent banner dismissal."""

    consent_btn = page.locator(accept_selector)
    if consent_btn.count() > 0:
        logger.info("Dismissing consent banner")
        consent_btn.first.click()
        page.locator(accept_selector).wait_for(state="hidden", timeout=5_000)

def dismiss_generic_popup(page: Page, button_text: str = "Accept") -> None:
    """Generic popup dismissal by text."""

    page.get_by_role("button", name=button_text).click()
