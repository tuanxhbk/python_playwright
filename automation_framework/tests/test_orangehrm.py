from playwright.sync_api import Page, expect
from pages.login_page import LoginPage

def test_orangehrm_title(page: Page):
    login = LoginPage(page)
    login.goto()
    expect(page).to_have_title("OrangeHRM")

def test_orangehrm_login(page: Page):
    login = LoginPage(page)
    login.goto()
    login.login("Admin", "admin123")
    expect(page.locator("xpath=//button[contains(@class, 'orangehrm-upgrade-button')]")).to_be_visible()