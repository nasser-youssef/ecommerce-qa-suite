# E-commerce QA suite

Manual and automated testing for an e-commerce web application: catalogue, search, product page, cart, checkout, orders and the API behind them.

## What is here

| Path | Contents |
| --- | --- |
| [test-plan.md](test-plan.md) | Objective, scope, environment, approach, risks, entry and exit criteria |
| [test-cases.md](test-cases.md) | 42 test cases: 20 executed with results, 22 designed for the full platform |
| [defect-log.md](defect-log.md) | 8 defects with steps, expected, actual, severity and priority |
| `*_page.py` | Page objects: login, product list, cart, checkout |
| `test_*.py` | 8 pytest tests covering login, listing, sorting, cart and checkout |
| `.github/workflows/tests.yml` | Runs the suite in GitHub Actions on every push |

## The automation

Selenium WebDriver with pytest, page object model, headless Chrome. It runs against the public demo store so the pipeline is green without a private environment; point `BASE_URL` at the application under test and the same page objects drive it.

```bash
pip install -r requirements.txt
pytest -v
```

Environment overrides: `BASE_URL`, `SHOP_USER`, `SHOP_PASSWORD`.

**Coverage:** valid login, wrong password, locked account, product count, sorting by price, adding to the cart, removing from the cart, and a complete checkout to the confirmation page. Eight tests, all passing locally on three consecutive runs before the first push.

## Results

- Manual: 20 cases executed on the demo store, 15 passed, 5 failed, each failure written up in the defect log.
- Defects: 8 open, 4 of them High, each reproduced twice before it was logged.
- Automation: 8 tests, green in CI.

## Notes

The demo store publishes practice accounts that carry defects on purpose; `problem_user`, `error_user` and `visual_user` are three of them. Those defects are labelled with the account they were found on, so nothing here is presented as a defect of the normal customer journey when it is not.
