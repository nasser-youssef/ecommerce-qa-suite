"""Single product page."""

from selenium.webdriver.common.by import By

from base_page import BasePage


class ProductPage(BasePage):
    NAME = (By.CLASS_NAME, "inventory_details_name")
    PRICE = (By.CLASS_NAME, "inventory_details_price")
    DESCRIPTION = (By.CLASS_NAME, "inventory_details_desc")
    ADD = (By.CSS_SELECTOR, "button[data-test^='add-to-cart']")
    BACK = (By.ID, "back-to-products")

    def name(self):
        return self.text_of(self.NAME)

    def price(self):
        return self.text_of(self.PRICE)

    def description(self):
        return self.text_of(self.DESCRIPTION)

    def add_to_cart(self):
        self.click(self.ADD)

    def back_to_products(self):
        self.click(self.BACK)
        self.wait.until(lambda driver: "inventory.html" in driver.current_url)
