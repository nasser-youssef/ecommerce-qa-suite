"""Checkout journey: customer form, overview, confirmation."""

from cart_page import CartPage
from checkout_page import CheckoutPage


def _to_checkout(inventory):
    inventory.open_cart()
    cart = CartPage(inventory.driver)
    cart.start_checkout()
    return CheckoutPage(inventory.driver)


def test_complete_checkout_reaches_confirmation(inventory_page):
    inventory_page.add_first_item()
    checkout = _to_checkout(inventory_page)
    checkout.fill_customer("Nasser", "Youssef", "44519")
    checkout.continue_to_overview()

    totals = checkout.totals()
    assert totals["item_total"].startswith("Item total")
    assert totals["total"].startswith("Total")

    checkout.finish_order()
    assert "Thank you for your order" in checkout.confirmation()


def test_missing_first_name_blocks_progress(inventory_page):
    inventory_page.add_first_item()
    checkout = _to_checkout(inventory_page)
    checkout.fill_customer("", "Youssef", "44519")
    checkout.continue_to_overview()
    assert "First Name is required" in checkout.error_message()


def test_missing_postal_code_blocks_progress(inventory_page):
    inventory_page.add_first_item()
    checkout = _to_checkout(inventory_page)
    checkout.fill_customer("Nasser", "Youssef", "")
    checkout.continue_to_overview()
    assert "Postal Code is required" in checkout.error_message()


def test_overview_lists_the_ordered_products(inventory_page):
    inventory_page.add("Sauce Labs Backpack")
    inventory_page.add("Sauce Labs Bike Light")
    checkout = _to_checkout(inventory_page)
    checkout.fill_customer("Nasser", "Youssef", "44519")
    checkout.continue_to_overview()
    assert sorted(checkout.overview_names()) == ["Sauce Labs Backpack", "Sauce Labs Bike Light"]


def test_totals_add_up(inventory_page):
    inventory_page.add("Sauce Labs Backpack")
    checkout = _to_checkout(inventory_page)
    checkout.fill_customer("Nasser", "Youssef", "44519")
    checkout.continue_to_overview()
    totals = checkout.totals_as_numbers()
    assert round(totals["item_total"] + totals["tax"], 2) == totals["total"]


def test_cancel_from_the_form_returns_to_the_cart(inventory_page):
    inventory_page.add_first_item()
    checkout = _to_checkout(inventory_page)
    checkout.cancel()
    assert "cart.html" in inventory_page.driver.current_url


def test_finishing_clears_the_cart_badge(inventory_page):
    inventory_page.add_first_item()
    checkout = _to_checkout(inventory_page)
    checkout.fill_customer("Nasser", "Youssef", "44519")
    checkout.continue_to_overview()
    checkout.finish_order()
    assert "Thank you for your order" in checkout.confirmation()
    assert inventory_page.badge_count() == 0
