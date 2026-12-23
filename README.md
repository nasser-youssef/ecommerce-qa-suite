# E-commerce QA suite

![Python](https://img.shields.io/badge/Python-0D1117?style=flat-square&logo=python&logoColor=00E5FF) ![Selenium](https://img.shields.io/badge/Selenium_WebDriver-0D1117?style=flat-square&logo=selenium&logoColor=00E5FF) ![pytest](https://img.shields.io/badge/pytest-0D1117?style=flat-square&logo=pytest&logoColor=00E5FF) ![cases](https://img.shields.io/badge/cases-42-0D1117?style=flat-square) ![tests](https://img.shields.io/badge/tests-39-0D1117?style=flat-square) ![defects](https://img.shields.io/badge/defects-9-0D1117?style=flat-square)

Manual and automated testing for an e-commerce web application: login, catalogue, product page, sorting, cart, checkout and order confirmation.

## What is here

| Path | Contents |
| --- | --- |
| [test-plan.md](test-plan.md) | Objective, scope, environment, approach, risks, entry and exit criteria |
| [test-cases.md](test-cases.md) | 42 test cases: 20 executed with results, 22 designed for the full platform |
| [defect-log.md](defect-log.md) | 9 defects with steps, expected, actual, severity and priority |
| `*_page.py` | Page objects: login, inventory, product, cart, checkout |
| `test_*.py` | 39 pytest tests across login, catalogue, product page, cart, checkout and the practice accounts |
| `.github/workflows/tests.yml` | Runs the suite in GitHub Actions on every push |

## The automation

Selenium WebDriver with pytest, page object model, headless Chrome. It runs against the public demo store so the pipeline is green without a private environment; point `BASE_URL` at the application under test and the same page objects drive it.

```bash
pip install -r requirements.txt
pytest -v
```

Environment overrides: `BASE_URL`, `SHOP_USER`, `SHOP_PASSWORD`.

| Suite | Tests | Coverage |
| --- | --- | --- |
| `test_login.py` | 6 | valid login, wrong password, locked account, empty username, empty password, error banner |
| `test_inventory.py` | 11 | six products, all four sort orders, sorting keeps the catalogue, price format, add and remove from the listing, badge counts |
| `test_product_detail.py` | 4 | product page matches the listing, description, add from the detail page, back to the catalogue |
| `test_cart.py` | 6 | cart contents and prices, two products, quantity, remove one line, survives a reload, continue shopping |
| `test_checkout.py` | 7 | complete journey, missing first name, missing postal code, overview contents, totals arithmetic, cancel, badge cleared |
| `test_practice_accounts.py` | 5 | the store's deliberate defects, pinned as expected failures (see below) |

## Results

Run on 23 December 2026, Python 3.10, Selenium 4.55, Chrome 159:

```
34 passed, 5 xfailed in 86.24s
```

- **39 automated tests**: 34 pass against the standard customer account.
- **5 expected failures**, one per defect the store ships on its published practice accounts: `problem_user` shows a placeholder image for every product (DEF-001) and ignores sorting (DEF-002); `error_user` throws a JavaScript alert when sorting (DEF-006); `visual_user` is shown different prices (DEF-007); `performance_glitch_user` takes over six seconds to show the catalogue (DEF-009).
- Each is marked `xfail(strict=True, reason="DEF-00x")`. The build stays green while the defect is open and turns red the moment the store fixes one, so the defect log cannot go stale.
- Manual: 20 cases executed on the demo store, 15 passed, 5 failed, each failure written up in the defect log.
- Defects: 9 open, 4 of them High.

## Notes

The demo store publishes practice accounts that carry defects on purpose; `problem_user`, `error_user` and `visual_user` are three of them. Those defects are labelled with the account they were found on, so nothing here is presented as a defect of the normal customer journey when it is not.

One case was written and then removed: `problem_user` was suspected of not adding to the cart at all. Under a proper wait the badge does appear, so the suspicion was wrong and no defect was logged for it.
