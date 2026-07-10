from pages.base_page import BasePage


class CartPage(BasePage):
    url = 'https://www.saucedemo.com/cart.html'

    def remove_product(self, product):
        product_locator = self.page.get_by_role("link", name=product)
        product_locator.locator("..").locator(".item_pricebar button").click()

    def is_cart_empty(self):
        return self.page.locator('.removed_cart_item').count() > 0
