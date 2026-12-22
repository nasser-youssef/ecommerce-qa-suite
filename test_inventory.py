"""Product list, sorting and the cart."""

from cart_page import CartPage


def test_inventory_lists_six_products(inventory_page):
    assert inventory_page.item_count() == 6
    assert all(name for name in inventory_page.names())


def test_sort_price_low_to_high_orders_prices(inventory_page):
    inventory_page.sort_by("lohi")
    prices = inventory_page.prices()
    assert prices == sorted(prices)


def test_add_to_cart_updates_badge(inventory_page):
    inventory_page.add_first_item()
    assert inventory_page.badge_count() == 1


def test_remove_from_cart_empties_it(inventory_page):
    inventory_page.add_first_item()
    inventory_page.open_cart()
    cart = CartPage(inventory_page.driver)
    cart.wait_for_count(1)
    cart.remove_all()
    cart.wait_for_count(0)
