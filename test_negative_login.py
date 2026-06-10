import pytest
from playwright.sync_api import Page, expect 
@pytest.mark.parametrize("username, password, expected_error", [
    ("standard_user", "wrong_password", "Username and password do not match"),
    ("wrong_user", "secret_sauce", "Username and password do not match"),
    ("locked_out_user", "secret_sauce", "Sorry, this user has been locked out"),])
def test_negative_login(page: Page, username, password, expected_error):    
    page.goto("https://www.saucedemo.com")
    page.get_by_placeholder("Username").fill(username)
    page.get_by_placeholder("Password").fill(password)
    page.get_by_role("button", name="Login").click()
    expect(page).to_have_url("https://www.saucedemo.com/")
    expect(page.get_by_text(expected_error)).to_be_visible()
    