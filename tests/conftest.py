import os

import pytest
from playwright.sync_api import Page

from tests.data.users import VALID_USER
from tests.pages.dashboard_page import DashboardPage
from tests.pages.login_page import LoginPage

@pytest.fixture(scope="session")
def base_url() -> str:
    return os.getenv("BASE_URL", "http://localhost:5173")


@pytest.fixture
def clear_local_storage(page: Page, base_url: str) -> None:
    page.goto(base_url)
    page.evaluate(
        """
        window.localStorage.clear();
        window.sessionStorage.clear();
        """
    )


@pytest.fixture
def login_page(page: Page) -> LoginPage:
    return LoginPage(page)


@pytest.fixture
def dashboard_page(page: Page) -> DashboardPage:
    return DashboardPage(page)


@pytest.fixture
def fresh_login_page(login_page, clear_local_storage, base_url):
    login_page.assert_loaded()
    return login_page


@pytest.fixture
def logged_in_dashboard(fresh_login_page, dashboard_page):
    fresh_login_page.login(VALID_USER["username"], VALID_USER["password"])
    dashboard_page.assert_loaded()
    return dashboard_page


