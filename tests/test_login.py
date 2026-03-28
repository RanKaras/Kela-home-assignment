import pytest
import allure
from playwright.sync_api import expect

from tests.data.users import VALID_USER


@pytest.mark.login
@pytest.mark.availability
def test_login_page_availability(fresh_login_page):
    with allure.step("Verify login submit button is visible"):
        expect(fresh_login_page.by_test_id(fresh_login_page.SUBMIT_BUTTON)).to_be_visible()


@pytest.mark.login
def test_valid_login(fresh_login_page, dashboard_page):
    with allure.step("Login with valid credentials"):
        fresh_login_page.login(VALID_USER["username"], VALID_USER["password"])
    with allure.step("Verify dashboard is loaded"):
        dashboard_page.assert_loaded()


@pytest.mark.login
@pytest.mark.error_handling
@pytest.mark.parametrize(
    "username,password,expected_error",
    [
        pytest.param("kela_user", "123", "Password must be at least 4 characters", id="short-password"),
        pytest.param("", "1234", "Please enter username and password", id="empty-username"),
        pytest.param("kela_user", "", "Please enter username and password", id="empty-password"),
        pytest.param("", "", "Please enter username and password", id="empty-credentials"),
        pytest.param("   ", "   ", "Please enter username and password", id="whitespace-only-credentials"),
    ],
)
def test_login_validation_errors(fresh_login_page, username, password, expected_error):
    with allure.step("Submit login with invalid credentials"):
        fresh_login_page.login(username, password)
    with allure.step("Verify login validation error message"):
        expect(fresh_login_page.by_test_id(fresh_login_page.ERROR_TEXT)).to_have_text(
            expected_error
        )


@pytest.mark.xfail(reason="Known bug: logout does not clear previous user data", strict=False)
@pytest.mark.login
def test_new_session_does_not_show_previous_user_tasks(fresh_login_page, dashboard_page):
    with allure.step("Login as user A and create task"):
        fresh_login_page.login("user_a", "1234")
        dashboard_page.assert_loaded()
        dashboard_page.add_task("User A task", "2 PM", "Should not leak")
        dashboard_page.by_test_id(dashboard_page.LOGOUT_BUTTON).click()

    with allure.step("Login as user B"):
        fresh_login_page.login("user_b", "1234")
        dashboard_page.assert_loaded()

    with allure.step("Verify user B does not see user A data"):
        expect(dashboard_page.by_test_id(dashboard_page.NO_TASKS_MESSAGE)).to_be_visible()