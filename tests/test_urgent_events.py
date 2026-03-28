import pytest
import allure
from playwright.sync_api import expect

from tests.utils.validation import verify_required_field_invalid


@pytest.mark.urgent_events
@pytest.mark.parametrize(
    "event_type_label,time_text,description,is_urgent",
    [
        pytest.param("Attack event", "Now", "Critical alert", True, id="attack-urgent"),
        pytest.param("Assault event", "Later", "Regular priority", False, id="assault-non-urgent"),
        pytest.param("Breach event", "ASAP", "Security escalation", True, id="breach-urgent"),
        pytest.param("Red event", "Tonight", "Monitoring only", False, id="red-non-urgent"),
    ],
)
def test_add_urgent_event_variants(logged_in_dashboard, event_type_label, time_text, description, is_urgent):
    with allure.step("Create urgent event variant"):
        logged_in_dashboard.add_urgent_event(
            event_type_label=event_type_label,
            time_text=time_text,
            description=description,
            mark_urgent=is_urgent,
        )

    with allure.step("Verify created urgent event values"):
        logged_in_dashboard.verify_urgent_event_values(
            event_type=event_type_label,
            time_text=time_text,
            description=description,
            is_urgent=is_urgent,
        )


@pytest.mark.urgent_events
def test_delete_urgent_event(logged_in_dashboard):
    event_type_label = "Red event"
    with allure.step("Create and delete urgent event"):
        logged_in_dashboard.add_urgent_event(event_type_label=event_type_label, description="Remove me")
        logged_in_dashboard.delete_urgent_event_by_type(event_type_label)

    with allure.step("Verify no urgent events remain"):
        logged_in_dashboard.verify_no_urgent_events()


@pytest.mark.urgent_events
@pytest.mark.error_handling
def test_add_urgent_event_requires_type(logged_in_dashboard):
    with allure.step("Attempt to add urgent event without type"):
        logged_in_dashboard.open_add_urgent_event_dialog()
        logged_in_dashboard.by_test_id(logged_in_dashboard.URGENT_TIME_INPUT).fill("Now")
        logged_in_dashboard.by_test_id(logged_in_dashboard.URGENT_DESCRIPTION_INPUT).fill("Missing type")
        logged_in_dashboard.by_test_id(logged_in_dashboard.URGENT_ADD_BUTTON).click()

    with allure.step("Verify required type validation is triggered"):
        verify_required_field_invalid(logged_in_dashboard, logged_in_dashboard.URGENT_TYPE_SELECT)

