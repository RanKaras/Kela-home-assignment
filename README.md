# KELA — UI Automation (Python + Playwright)

Automated end-to-end tests for the KELA home-assignment app: **Login**, **Dashboard** (tasks, urgent events, event history).  
This repo contains the React app **and** the Playwright test suite in `tests/`.

---

## Framework and design choices

- **Python, pytest, pytest-playwright** — Widely used, good IDE support, and Playwright’s built-in tracing, video, and screenshots on failure.
- **Page Object Model (POM)** — UI locators and actions live in `tests/pages/` (`LoginPage`, `DashboardPage`) so tests read as scenarios, not raw selectors. Shared selectors use `data-testid` from the app for stability.
- **Fixtures** (`tests/conftest.py`) — `fresh_login_page` clears storage and lands on login; `logged_in_dashboard` performs a real UI login and asserts the dashboard. Keeps setup explicit and reusable.
- **Helpers** — `tests/utils/validation.py` holds small shared checks (e.g. HTML5 `checkValidity()` for required fields) without duplicating logic in every test.
- **Allure** — `allure.step` groups actions into named steps so scenarios stay easy to follow in code and in the report. **Allure reports** (HTML via the Allure CLI) are used to review test results, steps, and failures in one place.
- **Cross-browser** — pytest-playwright supports **Chromium**, **Firefox**, and **WebKit**. With no `--browser` flag, runs default to **Chromium**; pass one or more `--browser` values to target engines or run the same suite on all of them (see **Run on different browsers**).
- **Markers** — Tests are tagged (`access_control`, `login`, `tasks`, `urgent_events`, `events_history`, `e2e`, `availability`, `error_handling`) for filtering; see **Run tests by tag**.
- **Known issues** — Some expectations are documented as product gaps or defects using `@pytest.mark.xfail` plus entries in `BUGS.md`.

---

## Prerequisites

- **Node.js** (for the Vite app)
- **Python 3.12 or 3.13** (recommended; avoid 3.14 for Playwright wheel compatibility on Windows unless you use MSVC build tools)
- **Optional:** [Allure CLI](https://allurereport.org/docs/install/) for opening generated Allure reports

---

## Install dependencies

### 1. Frontend (React / Vite)

```bash
npm install
```

### 2. Python virtual environment and test dependencies

**Windows (CMD):**

```cmd
py -3.12 -m venv .venv
.\.venv\Scripts\activate.bat
python -m pip install -U pip setuptools wheel
python -m pip install -r requirements.txt
python -m playwright install
```

### 3. Environment (optional)

Copy `.env.example` to `.env` and adjust if the app URL is not the default:

- `BASE_URL=http://localhost:5173`

---

## Run the application

```bash
npm run dev
```

App URL: `http://localhost:5173` (or your `BASE_URL`).

**Run tests with the dev server already running** in another terminal.

---

## Run tests

Default options from `pytest.ini` include **headed** mode and trace/video/screenshot **on failure**. If you omit `--browser`, pytest-playwright runs tests on **Chromium** only.

### Headed (default)

```bash
python -m pytest
```

### Headless

```bash
python -m pytest --headless
```

### Run on different browsers

Pass **`--browser`** one or more times (`chromium`, `firefox`, or `webkit`):

```bash
# Firefox only
python -m pytest --browser firefox

# WebKit only
python -m pytest --browser webkit

# Same tests on all three engines (each test runs 3×)
python -m pytest --browser chromium --browser firefox --browser webkit
```

Do **not** repeat the same `--browser` value twice (for example `--browser chromium` twice), or pytest will run those tests twice on that engine.

### Single file or test

```bash
python -m pytest tests/test_login.py
python -m pytest tests/test_e2e_valid_flow.py -v
```

### Run tests by tag (markers)

```bash
python -m pytest -m login
python -m pytest -m "tasks or urgent_events"
python -m pytest -m availability
python -m pytest -m access_control
python -m pytest -m e2e
python -m pytest -m error_handling
```

### Allure result files

```bash
python -m pytest --alluredir=allure-results
```

---

## View reports

### Playwright / pytest artifacts

On failure, traces, video, and screenshots are written under `test-results/` (see `pytest.ini` addopts).

### Allure report (requires Allure CLI)

1. Generate raw results:

   ```bash
   python -m pytest --alluredir=allure-results
   ```

2. Open the report in the browser:

   ```bash
   allure serve allure-results
   ```

3. Or generate a static folder:

   ```bash
   allure generate allure-results -o allure-report --clean
   allure open allure-report
   ```

Install Allure: [https://allurereport.org/docs/install/](https://allurereport.org/docs/install/)

---

## What the tests cover

| Area | Coverage |
|------|-----------|
| **Login** | Page availability, successful login, validation (short password, empty / whitespace credentials); session isolation after logout (`xfail` where product leaks data) |
| **Access control** | Unauthenticated visit to `/dashboard` redirects to login |
| **Dashboard** | Resilience when `tasks` in localStorage is invalid JSON (`xfail`) |
| **Tasks** | Availability of task UI, add task (full and default optional fields), delete by name, required name  |
| **Urgent events** | Controls availability, add variants (all event types × urgent flag), delete by type, required type validation |
| **Event history** | View Events control, empty history, history row after task creation; `xfail` for gaps (urgent in history, delete logging) |
| **E2E** | Login → create task & urgent event → verify → history → delete both → logout → login page |


Test modules live under `tests/`:

- `test_login.py`, `test_access_control.py`, `test_dashboard.py`, `test_tasks.py`, `test_urgent_events.py`, `test_events_history.py`, `test_e2e_valid_flow.py`

---

## Bugs found

See **[BUGS.md](BUGS.md)** for reproduced issues, severity, and steps. Known defects are also covered by tests marked **`@pytest.mark.xfail`** in the modules above.

---

## Assumptions and notes

- The app is **frontend-only**; auth and data use **`localStorage`** (no API tests).
- **Browsers:** With no `--browser` flag, the suite runs on **Chromium**. Firefox and WebKit are supported the same way once those engines are installed.
- Native HTML5 validation messages are **not** asserted by exact text (locale-dependent); tests use `checkValidity()` / invalid state where relevant.

## Reliability and flakiness

- Tests assume the **app is reachable** at `BASE_URL` (default `http://localhost:5173`) with **`npm run dev`** running before pytest. Starting the server first avoids connection failures that look like flaky tests.
- **Storage isolation:** `fresh_login_page` clears `localStorage` / `sessionStorage` once per test via a single navigation to the app origin (not `add_init_script`), so logins and dashboard state stay deterministic without wiping auth on every internal navigation.
- **Retries:** Playwright’s default auto-waiting is used; no extra pytest-rerun layer is configured. If CI is slow, increase timeouts in `pytest.ini` / Playwright config rather than adding sleeps in tests.

---

## Project layout (tests)

```
tests/
  conftest.py          # fixtures (base_url, clear_local_storage, fresh_login_page, logged_in_dashboard)
  pages/               # LoginPage, DashboardPage, BasePage
  data/                # shared test data (e.g. VALID_USER)
  utils/               # validation helpers
  test_*.py            # feature and E2E tests
```
