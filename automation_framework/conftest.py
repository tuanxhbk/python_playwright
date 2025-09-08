import pytest
from playwright.sync_api import Page

from automation_framework.pages.login_page import LoginPage

@pytest.fixture(scope="session")
def base_url():
    return "https://opensource-demo.orangehrmlive.com/"

@pytest.fixture
def page(page: Page) -> Page:
    timeout = 10000
    page.set_default_navigation_timeout(timeout)
    page.set_default_timeout(timeout)
    return page

@pytest.fixture
def login(page) -> LoginPage:
    return LoginPage(page)