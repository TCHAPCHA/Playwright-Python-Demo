from playwright.sync_api import Page

class BasePage:
    url = None

    def __init__(self, page: Page):
        self.page = page

    def open(self):
        if not self.url:
            raise ValueError("URL is empty")

        self.page.goto(self.url)