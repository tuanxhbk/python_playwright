from playwright.sync_api import Page, expect

def test_orangehrm_title(page: Page):
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    assert page.title() == "OrangeHRM"

def test_orangehrm_login(page: Page):
    page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    page.locator("xpath=//input[@name='username']").fill("Admin")
    page.locator("xpath=//input[@name='password']").fill("admin123")
    page.locator("xpath=//button[@type='submit']").click()
    # expect(page.title()).to_contain("Playwright")
    # page.fill("input[name='q']", "Playwright")
    # page.press("input[name='q']", "Enter")
    page.wait_for_selector("xpath=//button[contains(@class, 'orangehrm-upgrade-button')]")
    # assert "OrangeHRM" in page.title()
    assert page.locator("xpath=//button[contains(@class, 'orangehrm-upgrade-button')]").is_visible()