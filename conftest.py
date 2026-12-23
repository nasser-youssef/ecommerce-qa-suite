"""Shared fixtures: one headless Chrome session per test."""

import os

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from login_page import LoginPage

BASE_URL = os.getenv("BASE_URL", "https://www.saucedemo.com")
USERNAME = os.getenv("SHOP_USER", "standard_user")
PASSWORD = os.getenv("SHOP_PASSWORD", "secret_sauce")


@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--window-size=1280,800")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    browser = webdriver.Chrome(options=options)
    yield browser
    browser.quit()


@pytest.fixture
def login_page(driver):
    page = LoginPage(driver)
    page.open(BASE_URL)
    return page


@pytest.fixture
def inventory_page(login_page):
    login_page.login(USERNAME, PASSWORD)
    from inventory_page import InventoryPage

    return InventoryPage(login_page.driver)


@pytest.fixture
def shop(driver):
    """Log in and land on the product list; returns the inventory page object."""

    def _login(username=USERNAME, password=PASSWORD):
        page = LoginPage(driver)
        page.open(BASE_URL)
        page.login(username, password)
        from inventory_page import InventoryPage

        inventory = InventoryPage(driver)
        inventory.wait.until(lambda browser: "inventory.html" in browser.current_url)
        return inventory

    return _login
