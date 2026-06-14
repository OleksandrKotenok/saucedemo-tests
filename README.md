# SauceDemo Test Automation

UI test automation project for [saucedemo.com](https://www.saucedemo.com) — built as a hands-on learning project while transitioning from manual QA to automation.

## Tech Stack

- Python 3.13
- Playwright
- pytest
- Page Object Model (POM)


## What is tested

- Successful login flow (valid credentials, redirect to inventory, products visible)
- Negative login scenarios (parametrized): wrong password, non-existing user, locked out user

## How to run

1. Clone the repository
2. Create and activate virtual environment:
python3 -m venv venv
source venv/bin/activate
3. Install dependencies:
pip install pytest pytest-playwright
playwright install
4. Run tests:
pytest -v

