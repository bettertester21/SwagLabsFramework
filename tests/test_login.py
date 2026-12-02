import pytest
import allure

from pages.login_page import LoginPage
from utilities.excel_reader import ExcelReader


test_data = ExcelReader.read_data(
    "test_data/login_data.xlsx",
    "Login"
)


@allure.epic("SauceDemo Automation")
@allure.feature("Login Functionality")
class TestLogin:

    @pytest.mark.parametrize(
        "data",
        test_data,
        ids=[
            str(row["username"]) + "_" + str(row["expected"])
            for row in test_data
        ]
    )
    def test_login(self, driver, data):

        login_page = LoginPage(driver)

        with allure.step("Enter login credentials"):
            login_page.login(
                data["username"],
                data["password"]
            )

        with allure.step("Validate login result"):

            if data["expected"] == "success":

                assert "inventory" in driver.current_url

            elif data["expected"] == "locked":

                assert "locked out" in (
                    login_page.get_error_message().lower()
                )

            else:

                assert login_page.is_displayed(
                    login_page.ERROR_MESSAGE
                )
