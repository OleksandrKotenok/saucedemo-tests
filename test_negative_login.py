import pytest
from playwright.sync_api import Page, expect 
@pytest.mark.parametrize("username, password", [
    ("standard_user", "wrong_password"),
    ("wrong_user", "secret_sauce"),
    ("locked_out_user", "secret_sauce"),])
def test_negative_login(page: Page, username, password):    
    page.goto("https://www.saucedemo.com")
    page.get_by_placeholder("Username").fill(username)
    page.get_by_placeholder("Password").fill(password)
    page.get_by_role("button", name="Login").click()
    expect(page.get_by_text("Epic sadface")).to_be_visible()
    expect(page).to_have_url("https://www.saucedemo.com/")
    