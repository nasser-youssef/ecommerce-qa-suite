# Test cases - e-commerce platform

Two sets. The first was executed against the public demo store the automated suite runs on, so every result there is observed. The second is designed for the full platform and is ready to execute against staging.

Legend: **P** priority (H/M/L), **Result**: Pass, Fail, or Designed.

## A. Executed on the demo store, 22 December 2026

| ID | Module | Title | Steps | Expected | P | Result |
| --- | --- | --- | --- | --- | --- | --- |
| EC-01 | Login | Valid customer login | Enter a valid customer, click Login | Product list opens with 6 products | H | Pass |
| EC-02 | Login | Empty credentials | Click Login with both fields empty | `Username is required` | H | Pass |
| EC-03 | Login | Empty password | Enter username only, click Login | `Password is required` | H | Pass |
| EC-04 | Login | Wrong password | Enter a valid user and a wrong password | `Username and password do not match any user in this service` | H | Pass |
| EC-05 | Login | Locked account | Log in with the locked account | `Sorry, this user has been locked out.` | M | Pass |
| EC-06 | Catalogue | Listing contents | Open the product list | 6 products, each with name, description, price and image | H | Pass |
| EC-07 | Catalogue | Sort price ascending | Choose `Price (low to high)` | Prices ascend: 7.99, 9.99, 15.99, 15.99, 29.99, 49.99 | M | Pass |
| EC-08 | Catalogue | Add to cart from listing | Click `Add to cart` on one product | Button becomes `Remove`, header badge shows 1 | H | Pass |
| EC-09 | Catalogue | Second add increments badge | Add a second product | Badge increments by one | M | Pass |
| EC-10 | Cart | Cart contents | Open the cart with one product | Line shows name, description, quantity 1, price | H | Pass |
| EC-11 | Cart | Remove a line | Click `Remove` on the only line | Line disappears, badge cleared | H | Pass |
| EC-12 | Cart | Continue shopping | Click `Continue Shopping` | Product list opens | L | Pass |
| EC-13 | Checkout | Empty customer form | Checkout, click Continue with all fields empty | `Error: First Name is required` | H | Pass |
| EC-14 | Checkout | First name of spaces | First name = three spaces, rest valid, Continue | Rejected: a blank name is still blank | H | Fail - DEF-004 |
| EC-15 | Checkout | Postal code with letters | Zip = `abc-xyz`, rest valid, Continue | Rejected as an invalid postal code | M | Fail - DEF-005 |
| EC-16 | Checkout | Overview totals | One product at 7.99, open the overview | Item total 7.99, tax 0.64, total 8.63 | H | Pass |
| EC-17 | Checkout | Complete the order | Click `Finish` on the overview | `Checkout: Complete!` and `Thank you for your order!` | H | Pass |
| EC-18 | Catalogue | Product images are distinct | Compare the six product images on the seeded-defect account | Each product shows its own photo | M | Fail - DEF-001 |
| EC-19 | Catalogue | Sorting applies on the seeded-defect account | Choose `Price (low to high)` | List reorders and keeps the selection | M | Fail - DEF-002 |
| EC-20 | Checkout | Last name accepts input on the seeded-defect account | Type in Last Name | Field takes the text, first name unchanged | H | Fail - DEF-003 |

## B. Designed for the full platform, ready for staging

| ID | Module | Title | Steps | Expected | P | Result |
| --- | --- | --- | --- | --- | --- | --- |
| EC-21 | Search | Exact match | Search a product by its full name | Matching product first, others not shown | H | Designed |
| EC-22 | Search | Partial match | Search a partial name | All matching products listed | M | Designed |
| EC-23 | Search | No results | Search a string that matches nothing | Empty state with a way back to the catalogue | M | Designed |
| EC-24 | Search | Special characters | Search `%` and `'` | No error, no injection, empty state | M | Designed |
| EC-25 | Product page | Price and variant consistency | Open a product, change a variant | Price and stock update with the variant | H | Designed |
| EC-26 | Product page | Out of stock | Open a product with zero stock | `Add to cart` disabled with a stock message | H | Designed |
| EC-27 | Product page | Breadcrumb and back | Open a product from search, use the breadcrumb | Returns to the search results, not the full catalogue | L | Designed |
| EC-28 | Catalogue | Pagination | Move to page 2 of the catalogue | Page 2 items shown, page 1 not repeated | M | Designed |
| EC-29 | Cart | Quantity update | Change quantity from 1 to 3 | Line total and cart total update | H | Designed |
| EC-30 | Cart | Quantity zero | Set quantity to 0 | Line removed with a confirmation | M | Designed |
| EC-31 | Cart | Persistence | Add an item, sign out, sign in | Cart still holds the item | M | Designed |
| EC-32 | Cart | Price change after adding | Add an item, change its price in admin, reload the cart | Cart shows the current price and says it changed | H | Designed |
| EC-33 | Checkout | Address validation | Submit an incomplete address | Field-level errors, no order created | H | Designed |
| EC-34 | Checkout | Shipping option change | Switch shipping option | Total recalculates with the new shipping cost | H | Designed |
| EC-35 | Checkout | Expired card | Pay with an expired card token | Payment refused, order not created, cart kept | H | Designed |
| EC-36 | Checkout | Declined payment | Pay with a card the provider declines | Clear message, no order, retry possible | H | Designed |
| EC-37 | Checkout | Duplicate submit | Double-click Pay | One order created, one charge | H | Designed |
| EC-38 | Orders | Confirmation and history | Complete an order, open order history | Order listed with number, items, total and status | H | Designed |
| EC-39 | Orders | Cancel before dispatch | Cancel a paid order before dispatch | Status changes, stock returns, refund recorded | M | Designed |
| EC-40 | API | Payment endpoint validation | POST a payment with a missing amount | 400 with a field-level error, no charge | H | Designed |
| EC-41 | API | Inventory decrement | Pay for an order, read the product endpoint | Stock decreased by the ordered quantity, once | H | Designed |
| EC-42 | API | Cart isolation | Read another customer's cart by id | 403, no data returned | H | Designed |
