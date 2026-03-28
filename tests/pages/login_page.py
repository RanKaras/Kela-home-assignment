from playwright.sync_api import expect

from tests.pages.base_page import BasePage


class LoginPage(BasePage):
    USERNAME_INPUT = "login-username"
    PASSWORD_INPUT = "login-password"
    SUBMIT_BUTTON = "login-submit"
    ERROR_TEXT = "login-error"
    PAGE_ROOT = "login-page"

    def assert_loaded(self) -> None:
        expect(self.by_test_id(self.PAGE_ROOT)).to_be_visible()

    def open(self, base_url: str) -> None:
        self.goto(base_url)
        self.assert_loaded()

    def login(self, username: str, password: str) -> None:
        self.by_test_id(self.USERNAME_INPUT).fill(username)
        self.by_test_id(self.PASSWORD_INPUT).fill(password)
        self.by_test_id(self.SUBMIT_BUTTON).click()

    def error_message(self) -> str:
        return self.by_test_id(self.ERROR_TEXT).inner_text()
