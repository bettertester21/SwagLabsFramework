import pytest
import configparser
import os
import allure

from selenium import webdriver
from selenium.webdriver.chrome.options import Options


@pytest.fixture
def driver(request):

    config = configparser.ConfigParser()
    config.read("config/config.ini")

    browser = config["DEFAULT"]["browser"].lower()
    headless = config["DEFAULT"].getboolean("headless")

    if browser == "chrome":
        options = Options()

        if headless:
            options.add_argument("--headless=new")

        options.add_argument("--start-maximized")
        options.add_argument("--disable-notifications")

        driver = webdriver.Chrome(options=options)

    elif browser == "firefox":
        driver = webdriver.Firefox()

    else:
        raise ValueError(f"Unsupported browser: {browser}")

    driver.implicitly_wait(
        config["DEFAULT"].getint("implicit_wait")
    )

    driver.get(config["DEFAULT"]["url"])

    yield driver

    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:

        driver = item.funcargs.get("driver")

        if driver:
            os.makedirs("screenshots", exist_ok=True)

            screenshot = driver.get_screenshot_as_png()

            driver.save_screenshot(
                f"screenshots/{item.name}.png"
            )

            allure.attach(
                screenshot,
                name=item.name,
                attachment_type=allure.attachment_type.PNG
            )