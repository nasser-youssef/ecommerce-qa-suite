"""Defects of the demo store's published practice accounts.

Each case asserts the behaviour a customer should get. They are expected to
fail: the store ships these accounts with deliberate defects, and every one of
them is written up in defect-log.md. If the store ever fixes one, the case
starts passing and `strict=True` turns the build red until the marker is
removed - so the log cannot quietly go stale.
"""

import time

import pytest
from selenium.webdriver.support.ui import Select

from inventory_page import InventoryPage
from product_page import ProductPage


@pytest.mark.xfail(strict=True, reason="DEF-001: every product shows the same placeholder image on problem_user")
def test_problem_user_sees_a_photo_per_product(shop):
    inventory = shop("problem_user")
    assert len(set(inventory.images())) == 6, inventory.images()


@pytest.mark.xfail(strict=True, reason="DEF-002: sorting does not apply on problem_user")
def test_problem_user_sorting_reorders_the_list(shop):
    inventory = shop("problem_user")
    before = inventory.names()
    inventory.sort_by("lohi")
    assert inventory.prices() == sorted(inventory.prices()), before


@pytest.mark.xfail(strict=True, reason="DEF-006: sorting raises a JavaScript alert on error_user")
def test_error_user_sorting_does_not_raise_an_alert(shop):
    inventory = shop("error_user")
    inventory.sort_by("lohi")
    prices = inventory.prices()
    assert prices == sorted(prices)


@pytest.mark.xfail(strict=True, reason="DEF-007: visual_user is shown different prices for the same catalogue")
def test_visual_user_sees_the_catalogue_prices(shop):
    standard = dict(shop("standard_user").cards())
    visual = dict(shop("visual_user").cards())
    assert visual == standard


@pytest.mark.xfail(strict=True, reason="DEF-009: performance_glitch_user takes over six seconds to show the catalogue")
def test_performance_account_loads_the_catalogue_quickly(driver):
    from login_page import LoginPage

    page = LoginPage(driver)
    started = time.time()
    page.open("https://www.saucedemo.com")
    page.login("performance_glitch_user", "secret_sauce")
    inventory = InventoryPage(driver)
    inventory.wait.until(lambda browser: "inventory.html" in browser.current_url)
    elapsed = time.time() - started
    assert elapsed < 3.0, f"catalogue took {elapsed:.1f} s"
