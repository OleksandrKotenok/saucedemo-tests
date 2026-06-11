from playwright.sync_api import Page

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.username_field = page.get_by_placeholder("Username")
        self.password_field = page.get_by_placeholder("Password")
        self.login_button = page.get_by_role("button", name="Login")

    def open(self):
        self.page.goto("https://www.saucedemo.com")

    def login_as(self, username, password):
        self.username_field.fill(username)
        self.password_field.fill(password)
        self.login_button.click()