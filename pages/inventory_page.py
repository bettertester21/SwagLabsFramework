from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class InventoryPage(BasePage):

    INVENTORY_TITLE = (
        By.CLASS_NAME, "title"
    )

    ADD_TO_CART_BUTTON = (
        By.ID, "add-to-cart-sauce-labs-backpack"
    )

    CART_ICON = (
        By.CLASS_NAME, "shopping_cart_link"
    )

    SORT_DROPDOWN = (
        By.CLASS_NAME, "product_sort_container"
    )

    def get_page_title(self):
        return self.get_text(self.INVENTORY_TITLE)

    def add_product_to_cart(self):
        self.click(self.ADD_TO_CART_BUTTON)

    def open_cart(self):
        self.click(self.CART_ICON)

    def sort_products(self, value):
        from selenium.webdriver.support.ui import Select

        dropdown = self.wait.until(
            lambda d: d.find_element(*self.SORT_DROPDOWN)
        )

        Select(dropdown).select_by_value(value)