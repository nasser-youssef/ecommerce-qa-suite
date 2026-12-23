"""Cart contents and navigation."""

from cart_page import CartPage


def _cart(inventory):
    inventory.open_cart()
    return CartPage(inventory.driver)


def test_cart_lists_the_added_product(inventory_page):
    inventory_page.add("Sauce Labs Backpack")
    cart = _cart(inventory_page)
    cart.wait_for_count(1)
    assert cart.names() == ["Sauce Labs Backpack"]
    assert cart.prices() == ["$29.99"]


def test_two_products_in_the_cart(inventory_page):
    inventory_page.add("Sauce Labs Backpack")
    inventory_page.add("Sauce Labs Bike Light")
    cart = _cart(inventory_page)
    cart.wait_for_count(2)
    assert sorted(cart.names()) == ["Sauce Labs Backpack", "Sauce Labs Bike Light"]


def test_each_cart_line_has_quantity_one(inventory_page):
    inventory_page.add("Sauce Labs Onesie")
    cart = _cart(inventory_page)
    cart.wait_for_count(1)
    assert cart.quantities() == ["1"]


def test_removing_one_line_leaves_the_other(inventory_page):
    inventory_page.add("Sauce Labs Backpack")
    inventory_page.add("Sauce Labs Bike Light")
    cart = _cart(inventory_page)
    cart.wait_for_count(2)
    cart.remove("Sauce Labs Backpack")
    cart.wait_for_count(1)
    assert cart.names() == ["Sauce Labs Bike Light"]


def test_cart_survives_a_reload(inventory_page):
    inventory_page.add("Sauce Labs Bolt T-Shirt")
    cart = _cart(inventory_page)
    cart.wait_for_count(1)
    inventory_page.driver.refresh()
    cart.wait_for_count(1)
    assert cart.names() == ["Sauce Labs Bolt T-Shirt"]


def test_continue_shopping_returns_to_the_listing(inventory_page):
    inventory_page.add_first_item()
    cart = _cart(inventory_page)
    cart.continue_shopping()
    assert inventory_page.item_count() == 6
    assert inventory_page.badge_count() == 1
