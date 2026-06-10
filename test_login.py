from playwright.sync_api import Page, expect 
def test_successful_login(login_page: Page):
    login_page.get_by_placeholder("Username").fill("standard_user")
    login_page.get_by_placeholder("Password").fill("secret_sauce")
    login_page.get_by_role("button", name="Login").click()
    expect(login_page).to_have_url("https://www.saucedemo.com/inventory.html")
    expect(login_page.get_by_text("Products")).to_be_visible()


