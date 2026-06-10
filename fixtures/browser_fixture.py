import pytest
from playwright.sync_api import sync_playwright

from utils.browser_utils import get_browser_type


@pytest.fixture
def page(config):

    with sync_playwright() as p:

        browser_type = get_browser_type(p, config.get_browser())

        browser = browser_type.launch(
            headless=config.is_headless()
        )
        context = browser.new_context()
        page = context.new_page()

        yield page

        context.close()
        browser.close()