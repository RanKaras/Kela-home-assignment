import allure
import pytest
from playwright.sync_api import expect


@pytest.mark.xfail(reason="Known bug: dashboard crashes on invalid localStorage JSON", strict=False)
@pytest.mark.error_handling
def test_dashboard_renders_after_corrupted_tasks_json(fresh_login_page, page, base_url):
    with allure.step("Login and corrupt persisted tasks JSON"):
        fresh_login_page.login("kela_user", "1234")
        page.goto(base_url)
        page.evaluate("window.localStorage.setItem('tasks', 'not-json')")
        page.goto(f"{base_url}/dashboard")

    with allure.step("Verify dashboard still loads gracefully"):
        expect(page.get_by_test_id("dashboard-page")).to_be_visible()
