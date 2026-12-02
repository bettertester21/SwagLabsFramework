import allure

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


@allure.epic("SauceDemo Automation")
@allure.feature("Checkout Functionality")
class TestCheckout:

    @allure.title("Verify complete purchase workflow")
    def test_complete_checkout(self, driver):

        login = LoginPage(driver)

        with allure.step("Login to SauceDemo"):
            login.login(
                "standard_user",
                "secret_sauce"
            )

        inventory = InventoryPage(driver)

        with allure.step("Add product to cart"):
            inventory.add_product_to_cart()
            inventory.open_cart()

        cart = CartPage(driver)

        with allure.step("Proceed to checkout"):
            cart.click_checkout()

        checkout = CheckoutPage(driver)

        with allure.step("Enter customer information"):
            checkout.enter_customer_details(
                "John",
                "Smith",
                "520001"
            )

        with allure.step("Complete order"):
            checkout.finish_checkout()

        with allure.step("Verify successful order"):
            assert checkout.get_success_message() == (
                "Thank you for your order!"
            )
