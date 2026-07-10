from pages.base_page import BasePage
from playwright.sync_api import expect
from pages.inventory_page import InventoryPage


class LoginPage(BasePage):
    USERNAME_PLACEHOLDER = 'Username'
    PASSWORD_PLACEHOLDER = 'Password'
    ERROR = '.error-message-container'

    url = 'https://www.saucedemo.com/'

    def login(self, login, password):
        self.page.get_by_placeholder(self.USERNAME_PLACEHOLDER).fill(login)
        self.page.get_by_placeholder(self.PASSWORD_PLACEHOLDER).fill(password)
        self.page.get_by_role('button', name='Login').click()

        return InventoryPage(self.page)

    def check_error_text_is_(self, error_text):
        error = self.page.locator(self.ERROR)

        expect(error).to_have_text(error_text)
