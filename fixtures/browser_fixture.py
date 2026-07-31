import pytest
from playwright.sync_api import sync_playwright

from utils.browser_utils import get_browser_type
from utils.logger import get_logger

logger = get_logger("BrowserFixture")
@pytest.fixture
def browser(config, playwright):

    #with sync_playwright() as playwright:
        logger.info(
            f"Launching browser: {config.get_browser()}"
        )

        browser_type = get_browser_type(playwright, config.get_browser())

        browser = browser_type.launch(
            headless=config.is_headless()
        )

        yield browser

        logger.info(
            "Closing browser"
        )
        browser.close()