"""Cart page of the shop under test."""

from selenium.webdriver.common.by import By

from selenium.webdriver.support import expected_conditions as EC

from base_page import BasePage


class CartPage(BasePage):
    ITEMS = (By.CLASS_NAME, "cart_item")
    NAMES = (By.CLASS_NAME, "inventory_item_name")
    PRICES = (By.CLASS_NAME, "inventory_item_price")
    QUANTITIES = (By.CLASS_NAME, "cart_quantity")
    CHECKOUT = (By.ID, "checkout")
    CONTINUE = (By.ID, "continue-shopping")
    REMOVE_BUTTONS = (By.CSS_SELECTOR, "button[data-test^='remove']")

    def item_count(self):
        self.wait.until(EC.presence_of_element_located(self.CONTINUE))
        return len(self.driver.find_elements(*self.ITEMS))

    def wait_for_count(self, expected):
        self.wait.until(lambda driver: self.item_count() == expected)

    def names(self):
        self.item_count()
        return [element.text for element in self.driver.find_elements(*self.NAMES)]

    def prices(self):
        self.item_count()
        return [element.text for element in self.driver.find_elements(*self.PRICES)]

    def quantities(self):
        self.item_count()
        return [element.text for element in self.driver.find_elements(*self.QUANTITIES)]

    def remove(self, name):
        for item in self.driver.find_elements(*self.ITEMS):
            if item.find_element(By.CLASS_NAME, "inventory_item_name").text == name:
                item.find_element(By.CSS_SELECTOR, "button[data-test^='remove']").click()
                return
        raise AssertionError(f"no cart line named {name!r}")

    def continue_shopping(self):
        self.click(self.CONTINUE)
        self.wait.until(lambda driver: "inventory.html" in driver.current_url)

    def start_checkout(self):
        self.click(self.CHECKOUT)
        self.wait.until(lambda driver: "checkout-step-one.html" in driver.current_url)

    def remove_all(self):
        for button in self.driver.find_elements(*self.REMOVE_BUTTONS):
            button.click()
