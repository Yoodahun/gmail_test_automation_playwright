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
