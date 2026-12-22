# Test plan - e-commerce platform

## 1. Objective

Confirm that a customer can find a product, put it in the cart, pay and receive an order, and that the order, stock and payment records stay consistent afterwards.

## 2. Scope

In scope:

- Catalogue: listing, pagination, sorting, filters
- Search: exact, partial and empty results
- Product page: price, variants, stock state, images
- Cart: add, update quantity, remove, persistence
- Checkout: address, shipping options, tax and total, payment
- Orders: confirmation, order history, invoice
- API: product, cart, payment and inventory endpoints

Out of scope: performance and load, penetration testing, third-party payment provider internals, mobile apps.

## 3. Environment

- Browser: Chrome, desktop 1280x720, and one mobile viewport for responsive checks
- Environments: staging (data reset per cycle) and a public demo environment for the automated suite
- Data: test customer, two addresses, one saved card token from the provider's sandbox
- Test management: Jira for defects, test cases in this repository

## 4. Approach

Risk-based. Payment, order creation and stock updates carry the money and the customer promise, so they get the deepest coverage and the most negative cases. Catalogue and search get broad but shallow coverage. Every defect is reproduced twice before it is logged, with the request and response kept for API failures.

## 5. Entry and exit criteria

Entry: build deployed to staging, smoke suite green, test data loaded.

Exit: every case executed, no open blocker or critical defect, all high-priority cases passing, regression suite green.

## 6. Risks

- Payment sandbox behaves differently from production; results are indicative, not final.
- Stock is shared across test runs, so a concurrent order can change availability mid-test.
- Price and tax rounding differ by region; totals are checked against what the platform computes, not a hand calculation.

## 7. Deliverables

`test-cases.md`, `defect-log.md`, automation report from CI.
