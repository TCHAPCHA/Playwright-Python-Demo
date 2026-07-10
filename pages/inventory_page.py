from pages.base_page import BasePage
from playwright.sync_api import expect

class InventoryPage(BasePage):
    url = 'https://www.saucedemo.com/inventory.html'

    def add_product(self, product):
        product_locator = self.page.locator(".inventory_item_name").filter(has_text=product)
        product_locator.locator("../../..").locator(".pricebar button").click()

    def check_inventory_is_visible(self):
        expect(self.page.locator('.inventory_list')).to_be_visible()
