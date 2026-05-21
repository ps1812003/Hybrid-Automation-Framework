import pytest
import allure
import os

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

@pytest.fixture(scope="function")
def driver(request):

    options = webdriver.ChromeOptions()

    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(
        service=Service(
            ChromeDriverManager().install()
        ),
        options=options
    )

    driver.implicitly_wait(10)

    yield driver

    if request.node.rep_call.failed:

        if not os.path.exists(
            "screenshots"
        ):

            os.makedirs(
                "screenshots"
            )

        screenshot_path = (
            f"screenshots/"
            f"{request.node.name}.png"
        )

        driver.save_screenshot(
            screenshot_path
        )

        allure.attach.file(
            screenshot_path,
            name="Failure Screenshot",
            attachment_type=allure.attachment_type.PNG
        )

        print(
            f"\nScreenshot Saved:"
            f" {screenshot_path}"
        )

    driver.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(
    item,
    call
):

    outcome = yield

    rep = outcome.get_result()

    setattr(
        item,
        "rep_" + rep.when,
        rep
    )