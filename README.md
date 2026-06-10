# SauceDemo Test Automation

UI test automation project for [saucedemo.com](https://www.saucedemo.com) — built as a hands-on learning project while transitioning from manual QA to automation.

## Tech Stack

- Python 3.13
- Playwright
- pytest

## What is tested

- Successful login flow (valid credentials, redirect to inventory, products visible)
- Negative login scenarios (parametrized): wrong password, non-existing user, locked out user

## How to run

1. Clone the repository
2. Create and activate virtual environment: