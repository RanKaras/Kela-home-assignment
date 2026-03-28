import allure
import pytest
from playwright.sync_api import expect


@pytest.mark.access_control
@pytest.mark.error_handling
def test_dashboard_redirects_to_login_when_not_authenticated(page, base_url):
    with allure.step("Open dashboard route without prior login"):
        page.goto(f"{base_url}/dashboard")

    with allure.step("Verify login page is shown"):
        expect(page.get_by_test_id("login-page")).to_be_visible()
