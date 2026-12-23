"""Product list, sorting and cart badge."""

from cart_page import CartPage


def test_inventory_lists_six_products(inventory_page):
    assert inventory_page.item_count() == 6
    assert all(name for name in inventory_page.names())


def test_sort_price_low_to_high_orders_prices(inventory_page):
    inventory_page.sort_by("lohi")
    prices = inventory_page.prices()
    assert prices == sorted(prices)


def test_sort_price_high_to_low_orders_prices(inventory_page):
    inventory_page.sort_by("hilo")
    prices = inventory_page.prices()
    assert prices == sorted(prices, reverse=True)


def test_sort_name_a_to_z(inventory_page):
    inventory_page.sort_by("az")
    names = inventory_page.names()
    assert names == sorted(names)


def test_sort_name_z_to_a(inventory_page):
    inventory_page.sort_by("za")
    names = inventory_page.names()
    assert names == sorted(names, reverse=True)


def test_sorting_keeps_every_product(inventory_page):
    before = sorted(inventory_page.names())
    inventory_page.sort_by("lohi")
    assert sorted(inventory_page.names()) == before


def test_every_price_is_currency_formatted(inventory_page):
    for name, price in inventory_page.cards():
        assert price.startswith("$"), f"{name} has price {price}"
        assert len(price.split(".")[1]) == 2, f"{name} has price {price}"


def test_add_to_cart_updates_badge(inventory_page):
    inventory_page.add_first_item()
    assert inventory_page.badge_count() == 1


def test_adding_two_products_counts_two(inventory_page):
    inventory_page.add("Sauce Labs Backpack")
    inventory_page.add("Sauce Labs Bike Light")
    inventory_page.wait.until(lambda driver: inventory_page.badge_count() == 2)


def test_remove_from_listing_clears_the_badge(inventory_page):
    inventory_page.add("Sauce Labs Backpack")
    inventory_page.remove("Sauce Labs Backpack")
    inventory_page.wait.until(lambda driver: inventory_page.badge_count() == 0)


def test_remove_from_cart_empties_it(inventory_page):
    inventory_page.add_first_item()
    inventory_page.open_cart()
    cart = CartPage(inventory_page.driver)
    cart.wait_for_count(1)
    cart.remove_all()
    cart.wait_for_count(0)
