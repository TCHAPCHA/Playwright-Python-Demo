import pytest
from pages.login_page import LoginPage

LOGIN = 'standard_user'
PASSWORD = 'secret_sauce'

@pytest.fixture()
def login_inventory_page(page):
    login_page = LoginPage(page)
    login_page.open()
    return login_page.login(LOGIN, PASSWORD)

@pytest.fixture()
def add_product(page, login_inventory_page):
    inventory_page = login_inventory_page
    inventory_page.add_product("Sauce Labs Bolt T-Shirt")