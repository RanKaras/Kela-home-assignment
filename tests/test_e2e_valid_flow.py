import allure
import pytest
from playwright.sync_api import expect

from tests.data.users import VALID_USER


@pytest.mark.e2e
def test_e2e_full_lifecycle_flow(fresh_login_page, dashboard_page, login_page):
    task_name = "E2E task"
    urgent_type = "Breach event"

    with allure.step("Login with valid credentials"):
        fresh_login_page.login(VALID_USER["username"], VALID_USER["password"])
        dashboard_page.assert_loaded()

    with allure.step("Create a task and an urgent event"):
        dashboard_page.add_task(task_name, "9:30 AM", "Created in e2e flow")
        dashboard_page.add_urgent_event(
            event_type_label=urgent_type,
            time_text="Immediate",
            description="E2E urgent event",
            mark_urgent=True,
        )

    with allure.step("Verify task and urgent event details on the dashboard"):
        expect(dashboard_page.by_test_id(dashboard_page.TASK_NAME).first).to_have_text(task_name)
        dashboard_page.verify_urgent_event_values(
            event_type=urgent_type,
            time_text="Immediate",
            description="E2E urgent event",
            is_urgent=True,
        )

    with allure.step("Verify task creation appears in event history"):
        dashboard_page.toggle_events()
        expect(dashboard_page.by_test_id(dashboard_page.EVENT_ROW).first).to_contain_text(task_name)

    with allure.step("Delete created task and urgent event, then verify cleanup"):
        dashboard_page.delete_task_by_name(task_name)
        dashboard_page.delete_urgent_event_by_type(urgent_type)
        dashboard_page.verify_no_urgent_events()
        expect(dashboard_page.by_test_id(dashboard_page.NO_TASKS_MESSAGE)).to_be_visible()

    with allure.step("Logout and verify user returns to login page"):
        dashboard_page.by_test_id(dashboard_page.LOGOUT_BUTTON).click()
        login_page.assert_loaded()
