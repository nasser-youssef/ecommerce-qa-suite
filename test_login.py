"""Login behaviour."""

from selenium.webdriver.support import expected_conditions as EC

from inventory_page import InventoryPage


def test_valid_login_opens_inventory(login_page):
    login_page.login("standard_user", "secret_sauce")
    inventory = InventoryPage(login_page.driver)
    assert inventory.is_visible(inventory.TITLE)
    assert "inventory" in login_page.driver.current_url


def test_wrong_password_shows_error(login_page):
    login_page.login("standard_user", "wrong_password")
    assert "do not match any user" in login_page.error_message()


def test_locked_out_user_is_refused(login_page):
    login_page.login("locked_out_user", "secret_sauce")
    assert "locked out" in login_page.error_message()
