# Gmail Test Automation Playwright

This project converts the Selenium web-only behavior from `gmail_test_automation` to Playwright Python.

## Scope

- Converted: Gmail web signup flow, page objects, pytest cases, screenshot-on-failure behavior.
- Not converted: Appium, Android desired capabilities, platform branching.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
python -m playwright install chromium
```

## Run

```bash
pytest tests/run/web --headed --alluredir=./report --color=no
pytest tests/run/web --browser chromium --alluredir=./report --color=no
pytest tests/run/web/test_google_signup_happycase.py --headed --alluredir=./report --color=no
```

Use pytest-playwright options such as `--headed`, `--browser chromium`, and `--tracing retain-on-failure`.

## Verification

Latest local verification:

```bash
python -m compileall src tests
ruff check .
pytest --collect-only -q
pytest tests/run/web/test_google_signup_happycase.py --browser chromium --alluredir=./report --color=no
```

Result:

- 77 tests collected.
- Happy path smoke test passed.
- Full 77-test execution was not run because it is a long live Google signup flow.
