import pytest
from pages.login_page import LoginPage
from playwright.sync_api import Page

LOGIN = 'standard_user'
PASSWORD = 'secret_sauce'


def test_login(page: Page):
    login_page = LoginPage(page)
    login_page.open()
    inventory_page = login_page.login(LOGIN, PASSWORD)
    inventory_page.check_inventory_is_visible()

@pytest.mark.parametrize(
    "username,password,error",
    [
        ("", "", "Epic sadface: Username is required"),
        ("standard_user", "", "Epic sadface: Password is required"),
        ("standard_user", "wrong", "Epic sadface: Username and password do not match any user in this service"),
    ]
)
def test_invalid_login(page, username, password, error):
    login_page = LoginPage(page)
    login_page.open()

    login_page.login(username, password)
    login_page.check_error_text_is_(error)