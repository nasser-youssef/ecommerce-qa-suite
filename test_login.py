"""Login behaviour."""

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


def test_empty_username_is_reported(login_page):
    login_page.login("", "secret_sauce")
    assert "Username is required" in login_page.error_message()


def test_empty_password_is_reported(login_page):
    login_page.login("standard_user", "")
    assert "Password is required" in login_page.error_message()


def test_error_banner_is_visible(login_page):
    login_page.login("standard_user", "wrong_password")
    error = login_page.find(login_page.ERROR)
    assert error.is_displayed()
