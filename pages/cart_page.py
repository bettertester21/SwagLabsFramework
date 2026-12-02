from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CartPage(BasePage):

    CART_TITLE = (
        By.CLASS_NAME, "title"
    )

    CHECKOUT_BUTTON = (
        By.ID, "checkout"
    )

    CART_ITEM = (
        By.CLASS_NAME, "inventory_item_name"
    )

    def get_cart_title(self):
        return self.get_text(self.CART_TITLE)

    def get_cart_item(self):
        return self.get_text(self.CART_ITEM)

    def click_checkout(self):
        self.click(self.CHECKOUT_BUTTON)
