import allure

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage


@allure.epic("SauceDemo Automation")
@allure.feature("Product Functionality")
class TestInventory:

    @allure.title("Verify product sorting")
    def test_product_sorting(self, driver):

        login = LoginPage(driver)

        login.login(
            "standard_user",
            "secret_sauce"
        )

        inventory = InventoryPage(driver)

        assert inventory.get_page_title() == "Products"

        inventory.sort_products("az")

        assert inventory.get_page_title() == "Products"

    @allure.title("Verify adding product to cart")
    def test_add_product_to_cart(self, driver):

        login = LoginPage(driver)

        login.login(
            "standard_user",
            "secret_sauce"
        )

        inventory = InventoryPage(driver)

        inventory.add_product_to_cart()
        inventory.open_cart()

        from pages.cart_page import CartPage

        cart = CartPage(driver)

        assert cart.get_cart_item() == "Sauce Labs Backpack"
