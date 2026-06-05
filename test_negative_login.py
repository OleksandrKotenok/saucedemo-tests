from playwright.sync_api import Page, expect
def test_negative_login(page: Page):    
    page.goto("https://www.saucedemo.com")
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("wrong_password")
    page.get_by_role("button", name="Login").click()
    expect(page.get_by_text("Username and password do not match")).to_be_visible()
    expect(page).to_have_url("https://www.saucedemo.com/")
    