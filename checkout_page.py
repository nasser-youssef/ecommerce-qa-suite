"""Checkout pages of the shop under test: customer information, overview, confirmation."""

from selenium.webdriver.common.by import By

from base_page import BasePage


class CheckoutPage(BasePage):
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE = (By.ID, "continue")
    FINISH = (By.ID, "finish")
    ERROR = (By.CSS_SELECTOR, "[data-test='error']")
    ITEM_TOTAL = (By.CLASS_NAME, "summary_subtotal_label")
    TAX = (By.CLASS_NAME, "summary_tax_label")
    TOTAL = (By.CLASS_NAME, "summary_total_label")
    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")

    def fill_customer(self, first_name, last_name, postal_code):
        self.type(self.FIRST_NAME, first_name)
        self.type(self.LAST_NAME, last_name)
        self.type(self.POSTAL_CODE, postal_code)

    def continue_to_overview(self):
        self.click(self.CONTINUE)

    def finish_order(self):
        self.click(self.FINISH)

    def error_message(self):
        return self.text_of(self.ERROR)

    def totals(self):
        return {
            "item_total": self.text_of(self.ITEM_TOTAL),
            "tax": self.text_of(self.TAX),
            "total": self.text_of(self.TOTAL),
        }

    def confirmation(self):
        return self.text_of(self.COMPLETE_HEADER)
