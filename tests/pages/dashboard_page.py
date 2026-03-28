from playwright.sync_api import expect

from tests.pages.base_page import BasePage


class DashboardPage(BasePage):
    PAGE_ROOT = "dashboard-page"
    TITLE = "dashboard-title"
    USER_BADGE = "user-display"
    LOGOUT_BUTTON = "logout-btn"
    ADD_TASK_BUTTON = "add-task-btn"
    ADD_URGENT_EVENT_BUTTON = "add-urgent-event-btn"
    VIEW_EVENTS_BUTTON = "view-events-btn"
    TASK_NAME_INPUT = "task-name-input"
    TASK_TIME_INPUT = "task-time-input"
    TASK_DESCRIPTION_INPUT = "task-description-input"
    TASK_ADD_BUTTON = "task-add-btn"
    TASK_ITEM = "task-item"
    TASK_NAME = "task-name"
    TASK_TIME = "task-time"
    TASK_DESCRIPTION = "task-description"
    DELETE_TASK_BUTTON = "delete-task-btn"
    TASKS_LIST = "tasks-list"
    NO_TASKS_MESSAGE = "no-tasks-message"
    ADD_TASK_DIALOG = "add-task-dialog"

    URGENT_TYPE_SELECT = "urgent-event-type-select"
    URGENT_TIME_INPUT = "urgent-event-time-input"
    URGENT_DESCRIPTION_INPUT = "urgent-event-description-input"
    URGENT_TOGGLE = "urgent-event-toggle"
    URGENT_ADD_BUTTON = "urgent-event-add-btn"
    URGENT_ITEM = "urgent-event-item"
    URGENT_TYPE = "urgent-event-type"
    URGENT_TIME = "urgent-event-time"
    URGENT_DESCRIPTION = "urgent-event-description"
    DELETE_URGENT_BUTTON = "delete-urgent-event-btn"
    ADD_URGENT_DIALOG = "add-urgent-event-dialog"

    EVENTS_SECTION = "events-section"
    EVENT_ROW = "event-row"
    NO_EVENTS_MESSAGE = "no-events-message"

    def open(self, base_url: str) -> None:
        self.goto(f"{base_url}/dashboard")

    def assert_loaded(self) -> None:
        expect(self.by_test_id(self.PAGE_ROOT)).to_be_visible()
        expect(self.by_test_id(self.TITLE)).to_have_text("Task Board")

    def add_task(self, name: str, time_text: str = "", description: str = "") -> None:
        self.by_test_id(self.ADD_TASK_BUTTON).click()
        self.by_test_id(self.TASK_NAME_INPUT).fill(name)
        self.by_test_id(self.TASK_TIME_INPUT).fill(time_text)
        self.by_test_id(self.TASK_DESCRIPTION_INPUT).fill(description)
        self.by_test_id(self.TASK_ADD_BUTTON).click()

    def open_add_task_dialog(self) -> None:
        self.by_test_id(self.ADD_TASK_BUTTON).click()

    def delete_task_by_name(self, task_name: str) -> None:
        task_row = self.by_test_id(self.TASK_ITEM).filter(has=self.page.get_by_test_id(self.TASK_NAME).filter(has_text=task_name))
        task_row.get_by_test_id(self.DELETE_TASK_BUTTON).click()

    def add_urgent_event(
        self,
        event_type_label: str,
        time_text: str = "",
        description: str = "",
        mark_urgent: bool = False,
    ) -> None:
        self.by_test_id(self.ADD_URGENT_EVENT_BUTTON).click()
        self.by_test_id(self.URGENT_TYPE_SELECT).select_option(label=event_type_label)
        self.by_test_id(self.URGENT_TIME_INPUT).fill(time_text)
        self.by_test_id(self.URGENT_DESCRIPTION_INPUT).fill(description)
        if mark_urgent:
            self.by_test_id(self.URGENT_TOGGLE).check()
        self.by_test_id(self.URGENT_ADD_BUTTON).click()

    def open_add_urgent_event_dialog(self) -> None:
        self.by_test_id(self.ADD_URGENT_EVENT_BUTTON).click()

    def verify_urgent_event_values(
        self,
        *,
        event_type: str,
        time_text: str,
        description: str,
        is_urgent: bool,
    ) -> None:
        expect(self.by_test_id(self.URGENT_ITEM).first).to_be_visible()
        expect(self.by_test_id(self.URGENT_TYPE).first).to_have_text(event_type)
        expect(self.by_test_id(self.URGENT_TIME).first).to_have_text(time_text)
        expect(self.by_test_id(self.URGENT_DESCRIPTION).first).to_have_text(description)
        expect(self.by_test_id(self.URGENT_ITEM).first).to_have_attribute(
            "data-urgent", str(is_urgent).lower()
        )

    def delete_urgent_event_by_type(self, event_type: str) -> None:
        urgent_row = self.by_test_id(self.URGENT_ITEM).filter(
            has=self.page.get_by_test_id(self.URGENT_TYPE).filter(has_text=event_type)
        )
        urgent_row.get_by_test_id(self.DELETE_URGENT_BUTTON).click()

    def verify_no_urgent_events(self) -> None:
        expect(self.by_test_id(self.URGENT_ITEM)).to_have_count(0)

    def toggle_events(self) -> None:
        self.by_test_id(self.VIEW_EVENTS_BUTTON).click()
