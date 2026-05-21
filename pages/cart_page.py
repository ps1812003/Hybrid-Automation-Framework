from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class CartPage:

    add_to_cart_button = (
        By.ID,
        "add-to-cart-sauce-labs-backpack"
    )

    cart_badge = (
        By.CLASS_NAME,
        "shopping_cart_badge"
    )

    def __init__(self, driver):

        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def add_item_to_cart(self):

        button = self.wait.until(
            EC.presence_of_element_located(
                self.add_to_cart_button
            )
        )

        self.driver.execute_script(
            "arguments[0].click();",
            button
        )

    def get_cart_count(self):

        badge = self.wait.until(
            EC.presence_of_element_located(
                self.cart_badge
            )
        )

        return badge.text