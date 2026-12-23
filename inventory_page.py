"""Product list of the shop under test."""

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

from base_page import BasePage


class InventoryPage(BasePage):
    TITLE = (By.CLASS_NAME, "title")
    ITEMS = (By.CLASS_NAME, "inventory_item")
    ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    ITEM_PRICES = (By.CLASS_NAME, "inventory_item_price")
    IMAGES = (By.CSS_SELECTOR, ".inventory_item_img img")
    SORT = (By.CSS_SELECTOR, "[data-test='product-sort-container']")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    ADD_BUTTONS = (By.CSS_SELECTOR, "button[data-test^='add-to-cart']")

    def item_count(self):
        return len(self.wait.until(EC.presence_of_all_elements_located(self.ITEMS)))

    def names(self):
        elements = self.wait.until(EC.presence_of_all_elements_located(self.ITEM_NAMES))
        return [element.text for element in elements]

    def prices(self):
        elements = self.wait.until(EC.presence_of_all_elements_located(self.ITEM_PRICES))
        return [float(element.text.replace("$", "")) for element in elements]

    def cards(self):
        """Name and price of every product, read from the same card."""
        self.wait.until(EC.presence_of_all_elements_located(self.ITEMS))
        cards = []
        for item in self.driver.find_elements(*self.ITEMS):
            name = item.find_element(By.CLASS_NAME, "inventory_item_name").text
            price = item.find_element(By.CLASS_NAME, "inventory_item_price").text
            cards.append((name, price))
        return cards

    def images(self):
        return [element.get_attribute("src") for element in self.driver.find_elements(*self.IMAGES)]

    def sort_by(self, value):
        Select(self.find(self.SORT)).select_by_value(value)

    def _card(self, name):
        self.wait.until(EC.presence_of_all_elements_located(self.ITEMS))
        for item in self.driver.find_elements(*self.ITEMS):
            if item.find_element(By.CLASS_NAME, "inventory_item_name").text == name:
                return item
        raise AssertionError(f"no product card named {name!r}")

    def add(self, name):
        self._card(name).find_element(By.CSS_SELECTOR, "button[data-test^='add-to-cart']").click()

    def remove(self, name):
        self._card(name).find_element(By.CSS_SELECTOR, "button[data-test^='remove']").click()

    def add_first_item(self):
        buttons = self.wait.until(EC.presence_of_all_elements_located(self.ADD_BUTTONS))
        buttons[0].click()
        self.wait.until(lambda driver: self.badge_count() >= 1)

    def badge_count(self):
        badges = self.driver.find_elements(*self.CART_BADGE)
        return int(badges[0].text) if badges else 0

    def open_cart(self):
        self.click(self.CART_LINK)
        self.wait.until(lambda driver: "cart.html" in driver.current_url)

    def open_product(self, name):
        self._card(name).find_element(By.CLASS_NAME, "inventory_item_name").click()
        self.wait.until(lambda driver: "inventory-item.html" in driver.current_url)
