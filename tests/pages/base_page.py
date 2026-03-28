from playwright.sync_api import Locator, Page


class BasePage:
    def __init__(self, page: Page) -> None:
        self.page = page

    def goto(self, url: str) -> None:
        self.page.goto(url)

    def by_test_id(self, test_id: str) -> Locator:
        return self.page.get_by_test_id(test_id)
