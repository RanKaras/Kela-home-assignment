# Bugs Found

## 1) Dashboard crashes on corrupted localStorage JSON
- **Severity:** High
- **Area:** Dashboard state initialization
- **Precondition:** User can open browser devtools.
- **Steps to reproduce:**
  1. Open the app and login.
  2. In browser console, run: `localStorage.setItem('tasks', 'not-json')`.
  3. Refresh or navigate to `/dashboard`.
- **Expected:** App should handle invalid persisted data and fallback to empty lists.
- **Actual:** App may fail to render dashboard due to unhandled `JSON.parse` error.
- **Notes:** Similar risk exists for `taskEvents` and `urgentEvents`.
- **Automated:** `tests/test_dashboard.py::test_dashboard_renders_after_corrupted_tasks_json` (`xfail`).

## 2) Add history remains stale after deleting the related task
- **Severity:** Medium
- **Area:** Tasks and events history consistency
- **Steps to reproduce:**
  1. Login and add a task.
  2. Open `View Events` and verify the "Task added" row exists.
  3. Delete the task from task list.
  4. Open `View Events` again.
- **Expected:** History should be updated (remove stale record or add clear "task deleted" event).
- **Actual:** Old "Task added" event remains, even though task no longer exists.
- **Automated:** `tests/test_events_history.py::test_history_has_no_row_for_deleted_task` (`xfail`).

## 3) Data leaks between users after logout/login
- **Severity:** High
- **Area:** Session isolation
- **Steps to reproduce:**
  1. Login as User A and add tasks/events.
  2. Logout.
  3. Login as User B.
- **Expected:** User B should start from clean state or isolated state.
- **Actual:** User A data remains visible for User B because only `authUser` is removed on logout.
- **Automated:** `tests/test_login.py::test_new_session_does_not_show_previous_user_tasks` (`xfail`).

## 4) Urgent events are not shown in Add History (View Events)
- **Severity:** Medium
- **Area:** Events history vs urgent events (data model / UI)
- **Steps to reproduce:**
  1. Log in and open the dashboard.
  2. Click **+ Add Urgent Event**, fill the form (type, optional time/description), and submit.
  3. Click **View Events** to open **Add History**.
- **Expected:** If the product treats “Events” as a full activity log, creating an urgent event should produce a visible history row (or equivalent) alongside task-related entries.
- **Actual:** **Add History** only reflects entries from `taskEvents` (created when a **task** is added). Urgent events are stored under `urgentEvents` and rendered in the **Urgent Events** section only — they never appear in the **View Events** list.
- **Automated:** `tests/test_events_history.py::test_events_history_logs_urgent_event_details` (`xfail`).



