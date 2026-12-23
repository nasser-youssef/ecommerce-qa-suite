"""Single product page."""

from product_page import ProductPage


def test_product_page_matches_the_listing(inventory_page):
    listing = dict(inventory_page.cards())
    inventory_page.open_product("Sauce Labs Backpack")
    product = ProductPage(inventory_page.driver)
    assert product.name() == "Sauce Labs Backpack"
    assert product.price() == listing["Sauce Labs Backpack"]


def test_product_page_has_a_description(inventory_page):
    inventory_page.open_product("Sauce Labs Bike Light")
    product = ProductPage(inventory_page.driver)
    assert len(product.description()) > 20


def test_add_from_product_page_updates_badge(inventory_page):
    inventory_page.open_product("Sauce Labs Onesie")
    product = ProductPage(inventory_page.driver)
    product.add_to_cart()
    inventory_page.wait.until(lambda driver: inventory_page.badge_count() == 1)


def test_back_button_returns_to_the_listing(inventory_page):
    inventory_page.open_product("Sauce Labs Fleece Jacket")
    product = ProductPage(inventory_page.driver)
    product.back_to_products()
    assert inventory_page.item_count() == 6
