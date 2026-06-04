from playwright.sync_api import expect


class BasePage:
    def __init__(self, page):
        self.page = page

    def navigate(self, url):
        self.page.goto(url)

    def get_url(self):
        return self.page.url

    def get_title(self):
        return self.page.title()

    def click(self, locator):
        self.page.locator(locator).click()

    def fill(self, locator, value):
        self.page.locator(locator).fill(value)

    def get_text(self, locator):
        element = self.page.locator(locator)
        expect(element).to_be_visible()
        return element.text_content()