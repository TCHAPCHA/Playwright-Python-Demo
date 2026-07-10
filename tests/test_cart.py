from playwright.sync_api import Page
from pages.cart_page import CartPage


def test_add_product(page: Page, login_inventory_page, add_product):
    cart_page = CartPage(page)
    cart_page.open()
    assert cart_page.is_cart_empty() == False

def test_remove_product(page: Page, login_inventory_page, add_product):
    cart_page = CartPage(page)
    cart_page.open()
    cart_page.remove_product("Sauce Labs Bolt T-Shirt")
    assert cart_page.is_cart_empty() == True
