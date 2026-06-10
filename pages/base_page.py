from playwright.sync_api import expect

from utils.logger import get_logger


class BasePage:
    def __init__(self, page):
        self.page = page
        self.logger = get_logger(self.__class__.__name__)

    def navigate(self, url):
        self.logger.info(f"Navigating to: {url}")
        self.page.goto(url)

    def get_url(self):
        return self.page.url

    def get_title(self):
        return self.page.title()

    def click(self, locator):
        self.logger.info(f"Clicking element: {locator}")
        self.page.locator(locator).click()

    def fill(self, locator, value):
        self.logger.info(f"Entering value: {value}, in : {locator}")
        self.page.locator(locator).fill(value)

    def get_text(self, locator):
        element = self.page.locator(locator)
        expect(element).to_be_visible()
        text = element.text_content()
        self.logger.info(f"Text value: {text}, in : {locator}")
        return text