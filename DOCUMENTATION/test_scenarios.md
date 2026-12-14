# Test Scenarios

Scenario coverage is grouped by the six modules in the instructor guideline. Detailed steps, data, expected outcomes, actual results, and statuses are in `TEST_CASES/test_cases.csv` and `TEST_CASES/test_cases.md`.

| Scenario Group | Coverage |
|---|---|
| **Login and Authentication** | Valid standard login; invalid username/password; empty fields; locked-out account; special-account login characterization; password masking; dismissing an error. |
| **Product Inventory** | Page and product visibility; catalog names/prices; product detail navigation and browser Back; add/remove controls; four sort orders; default sort; image/alt-text presence; cart badge behavior. |
| **Shopping Cart** | Open empty cart; validate selected name, price, quantity; remove one/all; continue shopping; proceed to checkout; multiple line items; empty-state badge. |
| **Checkout Information** | Valid customer details; first/last/postal required validation; all-empty form; numeric/alphanumeric postal values; long-name boundary; cancel navigation. |
| **Checkout Overview** | Selected items; subtotal for one/multiple products; 8% tax calculation; total arithmetic; cancel; finish. |
| **Order Completion and Logout** | Successful transaction; confirmation text; Back Home; menu/logout; direct route after logout; refresh of login page. |

## Test design notes

- Every scenario starts from a known state using a fresh browser fixture.
- Login and sorting variations are parametrized while each generated Pytest item retains its own case ID.
- The standard account is used for expected shopping behavior.
- `locked_out_user` is expected to fail authentication.
- `problem_user`, `performance_glitch_user`, `error_user`, and `visual_user` are used for login characterization only. Their intended anomaly behavior is not treated as an ordinary standard-account expectation.
