"""Cart page of the shop under test."""

from selenium.webdriver.common.by import By

from base_page import BasePage


class CartPage(BasePage):
    ITEMS = (By.CLASS_NAME, "cart_item")
    CHECKOUT = (By.ID, "checkout")
    REMOVE_BUTTONS = (By.CSS_SELECTOR, "button[data-test^='remove']")

    def item_count(self):
        return len(self.driver.find_elements(*self.ITEMS))

    def wait_for_count(self, expected):
        self.wait.until(lambda driver: self.item_count() == expected)

    def start_checkout(self):
        self.click(self.CHECKOUT)

    def remove_all(self):
        for button in self.driver.find_elements(*self.REMOVE_BUTTONS):
            button.click()
