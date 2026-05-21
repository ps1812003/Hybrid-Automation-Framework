import pytest
import time
import allure

from pages.login_page import LoginPage
from pages.cart_page import CartPage

from api.api_test import get_users_api

from database.db_manager import (
    create_table,
    insert_result
)

from utils.logger import setup_logger
from utils.excel_reader import get_login_data

logger = setup_logger()

@pytest.mark.parametrize(
    "username,password",
    get_login_data()
)

@allure.title("Hybrid Automation Test")
@allure.description(
    "Validates UI, API, and DB Flow"
)

def test_hybrid_flow(
    driver,
    username,
    password
):

    create_table()

    login_page = LoginPage(driver)
    cart_page = CartPage(driver)

    with allure.step("Open Website"):

        login_page.open_url()

        logger.info("Website Opened")

    with allure.step("Login To Application"):

        login_page.login(
            username,
            password
        )

        logger.info(
            f"Login Attempted: {username}"
        )

    time.sleep(2)

    current_url = driver.current_url

    if "inventory" in current_url:

        with allure.step("Add Item To Cart"):

            cart_page.add_item_to_cart()

            logger.info(
                "Item Added To Cart"
            )

        with allure.step("Validate Cart Count"):

            cart_count = (
                cart_page.get_cart_count()
            )

            assert cart_count == "1"

        with allure.step("Validate API Response"):

            response = get_users_api()

            assert response.status_code == 200

        with allure.step("Insert Result Into Database"):

            insert_result(
                username,
                "PASSED"
            )

        logger.info(
            f"Test Passed For: {username}"
        )

    else:

        with allure.step("Insert Failed Result"):

            insert_result(
                username,
                "FAILED"
            )

        logger.info(
            f"Login Failed For: {username}"
        )

        pytest.fail(
            f"Login Failed For User:"
            f" {username}"
        )