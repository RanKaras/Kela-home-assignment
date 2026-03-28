import pytest
import allure
from playwright.sync_api import expect

from tests.utils.validation import verify_required_field_invalid


@pytest.mark.tasks
@pytest.mark.availability
def test_tasks_section_availability(logged_in_dashboard):
    with allure.step("Verify task board section is ready (add button, list, empty state)"):
        expect(logged_in_dashboard.by_test_id(logged_in_dashboard.ADD_TASK_BUTTON)).to_be_visible()
        expect(logged_in_dashboard.by_test_id(logged_in_dashboard.TASKS_LIST)).to_be_visible()
        expect(logged_in_dashboard.by_test_id(logged_in_dashboard.NO_TASKS_MESSAGE)).to_be_visible()


@pytest.mark.tasks
def test_add_task_happy_path(logged_in_dashboard):
    with allure.step("Create a new task with full details"):
        logged_in_dashboard.add_task("Buy milk", "2:00 PM", "Remember lactose free")

    with allure.step("Verify created task is visible with expected name"):
        expect(logged_in_dashboard.by_test_id(logged_in_dashboard.TASK_ITEM).first).to_be_visible()
        expect(logged_in_dashboard.by_test_id(logged_in_dashboard.TASK_NAME).first).to_have_text("Buy milk")


@pytest.mark.tasks
def test_add_task_with_default_optional_values(logged_in_dashboard):
    with allure.step("Create task with only required name"):
        logged_in_dashboard.add_task("Default value task")

    with allure.step("Verify default values are applied"):
        expect(logged_in_dashboard.by_test_id(logged_in_dashboard.TASK_TIME).first).to_have_text(
            "Not specified"
        )
        expect(logged_in_dashboard.by_test_id(logged_in_dashboard.TASK_DESCRIPTION).first).to_have_text(
            "No description"
        )


@pytest.mark.tasks
def test_delete_task_removes_item(logged_in_dashboard):
    task_name = "Task to delete"
    with allure.step("Create and then delete a task"):
        logged_in_dashboard.add_task(task_name, "10:00", "Delete me")
        logged_in_dashboard.delete_task_by_name(task_name)

    with allure.step("Verify tasks list is empty"):
        expect(logged_in_dashboard.by_test_id(logged_in_dashboard.NO_TASKS_MESSAGE)).to_be_visible()


@pytest.mark.tasks
@pytest.mark.error_handling
def test_add_task_requires_name(logged_in_dashboard):
    with allure.step("Attempt to add task without required name"):
        logged_in_dashboard.open_add_task_dialog()
        logged_in_dashboard.by_test_id(logged_in_dashboard.TASK_TIME_INPUT).fill("3 PM")
        logged_in_dashboard.by_test_id(logged_in_dashboard.TASK_DESCRIPTION_INPUT).fill("Missing name")
        logged_in_dashboard.by_test_id(logged_in_dashboard.TASK_ADD_BUTTON).click()

    with allure.step("Verify required field validation is triggered"):
        verify_required_field_invalid(logged_in_dashboard, logged_in_dashboard.TASK_NAME_INPUT)


