import pytest
import allure
from playwright.sync_api import expect


@pytest.mark.events_history
def test_events_history_shows_empty_state(logged_in_dashboard):
    with allure.step("Open events history panel"):
        logged_in_dashboard.toggle_events()

    with allure.step("Verify empty-state history is visible"):
        expect(logged_in_dashboard.by_test_id(logged_in_dashboard.EVENTS_SECTION)).to_be_visible()
        expect(logged_in_dashboard.by_test_id(logged_in_dashboard.NO_EVENTS_MESSAGE)).to_be_visible()


@pytest.mark.events_history
def test_events_history_adds_row_when_task_created(logged_in_dashboard):
    with allure.step("Create task and open events history"):
        logged_in_dashboard.add_task("History task", "1 PM", "Track me")
        logged_in_dashboard.toggle_events()

    with allure.step("Verify history contains created task row"):
        expect(logged_in_dashboard.by_test_id(logged_in_dashboard.EVENT_ROW).first).to_contain_text(
            "History task"
        )



@pytest.mark.xfail(reason="Known gap: urgent event actions are not logged in history", strict=False)
@pytest.mark.events_history
def test_events_history_logs_urgent_event_details(logged_in_dashboard):
    event_type = "Breach event"
    time_text = "ASAP"
    description = "Security escalation"

    with allure.step("Create urgent event and open events history"):
        logged_in_dashboard.add_urgent_event(
            event_type_label=event_type,
            time_text=time_text,
            description=description,
            mark_urgent=True,
        )
        logged_in_dashboard.toggle_events()

    with allure.step("Verify history row contains urgent event details"):
        expect(logged_in_dashboard.by_test_id(logged_in_dashboard.EVENT_ROW).first).to_contain_text(event_type)
        expect(logged_in_dashboard.by_test_id(logged_in_dashboard.EVENT_ROW).first).to_contain_text(time_text)
        expect(logged_in_dashboard.by_test_id(logged_in_dashboard.EVENT_ROW).first).to_contain_text(description)


@pytest.mark.xfail(reason="Known gap: delete actions are not fully logged in history", strict=False)
@pytest.mark.events_history
def test_events_history_logs_create_and_delete_actions(logged_in_dashboard):
    task_name = "Log lifecycle task"
    urgent_type = "Red event"

    with allure.step("Create and delete task and urgent event"):
        logged_in_dashboard.add_task(task_name, "2 PM", "Create and delete")
        logged_in_dashboard.delete_task_by_name(task_name)
        logged_in_dashboard.add_urgent_event(event_type_label=urgent_type, description="Create and delete event")
        logged_in_dashboard.delete_urgent_event_by_type(urgent_type)
        logged_in_dashboard.toggle_events()

    with allure.step("Verify lifecycle entries are present in history log"):
        events_rows = logged_in_dashboard.by_test_id(logged_in_dashboard.EVENT_ROW)
        expect(events_rows).to_contain_text(task_name)
        expect(events_rows).to_contain_text("deleted")
        expect(events_rows).to_contain_text(urgent_type)
