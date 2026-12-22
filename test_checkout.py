"""Checkout journey through to the confirmation page."""

from cart_page import CartPage
from checkout_page import CheckoutPage


def test_complete_checkout_reaches_confirmation(inventory_page):
    inventory_page.add_first_item()
    inventory_page.open_cart()
    CartPage(inventory_page.driver).start_checkout()

    checkout = CheckoutPage(inventory_page.driver)
    checkout.fill_customer("Nasser", "Youssef", "44519")
    checkout.continue_to_overview()

    totals = checkout.totals()
    assert totals["item_total"].startswith("Item total")
    assert totals["total"].startswith("Total")

    checkout.finish_order()
    assert "Thank you for your order" in checkout.confirmation()
