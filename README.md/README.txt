# SauceDemo Playwright Tests

Automated login and checkout tests for https://www.saucedemo.com using Playwright and pytest.

## Setup
pip install pytest-playwright pytest-html
python -m playwright install chromium

## Run tests
python -m pytest test_login.py -v --headed

## Generate HTML report
python -m pytest test_login.py -v --html=report.html --self-contained-html

## Flaky tests
No flaky tests observed across 3 consecutive runs.