# Defect log - e-commerce platform

All entries below were reproduced on the public demo store the automated suite runs against, on 22 December 2026, in Chrome at 1280x720. Steps are from a fresh session. Severity is impact on the customer; priority is fix order.

| ID | Module | Summary | Severity | Priority | Status |
| --- | --- | --- | --- | --- | --- |
| DEF-001 | Catalogue | Every product shows the same placeholder image | Medium | Medium | Open |
| DEF-002 | Catalogue | Sort selection does not apply and reverts | High | High | Open |
| DEF-003 | Checkout | Last Name field does not accept input | High | High | Open |
| DEF-004 | Checkout | First name made of spaces is accepted | Low | Medium | Open |
| DEF-005 | Checkout | Postal code accepts letters and symbols | Low | Medium | Open |
| DEF-006 | Catalogue | Sorting throws a JavaScript alert and does nothing | High | High | Open |
| DEF-007 | Catalogue | Product prices differ from the catalogue | High | High | Open |
| DEF-008 | Catalogue | Add to cart button overflows its product card | Low | Low | Open |
| DEF-009 | Performance | Catalogue takes over six seconds on the slow practice account | Medium | Medium | Open |

---

## DEF-001 - Every product shows the same placeholder image

**Severity:** Medium **Priority:** Medium **Account:** problem_user

**Steps**

1. Log in as `problem_user`.
2. Open the product list.
3. Compare the image of each of the six products.

**Expected:** each product shows its own photograph.

**Actual:** all six images point to `/assets/sl-404-Cq1a9k9X.jpg`, the 404 placeholder, so every product looks identical and cannot be told apart by picture.

---

## DEF-002 - Sort selection does not apply and reverts

**Severity:** High **Priority:** High **Account:** problem_user

**Steps**

1. Log in as `problem_user`.
2. Choose `Price (low to high)` in the sort dropdown.
3. Repeat with `Price (high to low)`.

**Expected:** the list reorders by price and the dropdown keeps the chosen option.

**Actual:** the dropdown returns to `Name (A to Z)` immediately and the order never changes; the 29.99 backpack stays first instead of the 7.99 onesie. Reproduced on a fresh login with both price options.

---

## DEF-003 - Last Name field does not accept input

**Severity:** High **Priority:** High **Account:** problem_user

**Steps**

1. Log in as `problem_user` and add a product to the cart.
2. Open the cart and click `Checkout`.
3. Type `Nasser` in First Name.
4. Click into Last Name and type `Youssef`.

**Expected:** Last Name shows `Youssef`, First Name stays `Nasser`.

**Actual:** Last Name stays empty and the typed characters land in First Name; after typing `Youssef` the first name held `f` and the last name was blank. The form cannot be completed, so the order cannot be placed.

---

## DEF-004 - First name made of spaces is accepted

**Severity:** Low **Priority:** Medium **Account:** standard_user

**Steps**

1. Log in as `standard_user` and add a product to the cart.
2. Open the cart and click `Checkout`.
3. First Name = three spaces, Last Name = `Youssef`, Zip = `44519`.
4. Click `Continue`.

**Expected:** the same validation as an empty field: `Error: First Name is required`.

**Actual:** the form proceeds to `Checkout: Overview` with a blank customer name. The required-field check does not trim the value.

---

## DEF-005 - Postal code accepts letters and symbols

**Severity:** Low **Priority:** Medium **Account:** standard_user

**Steps**

1. Log in as `standard_user` and add a product to the cart.
2. Open the cart and click `Checkout`.
3. First Name = `Nasser`, Last Name = `Youssef`, Zip = `abc-xyz`.
4. Click `Continue`.

**Expected:** the value is rejected as an invalid postal code.

**Actual:** accepted, and the order moves to the overview. No format validation exists on the field.

---

## DEF-006 - Sorting throws a JavaScript alert and does nothing

**Severity:** High **Priority:** High **Account:** error_user

**Steps**

1. Log in as `error_user`.
2. Choose any option in the sort dropdown.

**Expected:** the list sorts, no alert.

**Actual:** a browser alert appears: `Sorting is broken! This error has been reported to Backtrace.` The dropdown stays on `Name (A to Z)` and the order does not change.

---

## DEF-007 - Product prices differ from the catalogue

**Severity:** High **Priority:** High **Account:** visual_user

**Steps**

1. Log in as `visual_user`.
2. Read the price of each product.
3. Compare with the same products on `standard_user`.

**Expected:** the same catalogue prices for every account.

**Actual:** every price differs: backpack 31.19 vs 29.99, bike light 54.54 vs 9.99, bolt t-shirt 36.02 vs 15.99, fleece jacket 64.62 vs 49.99, onesie 62.41 vs 7.99, red t-shirt 26.70 vs 15.99.

**Impact:** the price shown at the point of sale is wrong, which is the most expensive kind of defect in a shop.

---

## DEF-008 - Add to cart button overflows its product card

**Severity:** Low **Priority:** Low **Account:** visual_user

**Steps**

1. Log in as `visual_user`.
2. Open the product list at 1280x720.
3. Look at the last product card.

**Expected:** the button sits inside the card, aligned with the others.

**Actual:** the button's right edge lands at 1182px against a card edge at 1163px, so it overflows the card and breaks the grid alignment.


---

## DEF-009 - Catalogue takes over six seconds on the slow practice account

**Severity:** Medium **Priority:** Medium **Account:** performance_glitch_user

**Steps**

1. Log in as `performance_glitch_user`.
2. Time the journey from the login page to a rendered product list.

**Expected:** the catalogue renders inside the three seconds the standard account takes.
**Actual:** 6.4 s, and every later navigation in the journey is slow in the same way.

**Impact:** a customer on this path abandons the basket before the catalogue paints. The same journey as `standard_user` takes about one second, so the delay is the account's data path, not the network.

**Evidence:** `test_practice_accounts.py::test_performance_account_loads_the_catalogue_quickly`, pinned as an expected failure.
