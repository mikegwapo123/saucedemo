# Executed Test Cases

Each actual result and status below is generated from the recorded JUnit XML; a failed automation assertion is not automatically an application defect.

## Login and Authentication

| ID | Scenario | Expected result | Actual result | Status |
|---|---|---|---|---|
| TC-LOGIN-001 | Log in with valid standard credentials | Redirect to inventory and display the six product cards. | Observed behavior matched the expected result. | PASS |
| TC-LOGIN-002 | Submit an unknown username | Display the invalid-credentials message and remain unauthenticated. | Observed behavior matched the expected result. | PASS |
| TC-LOGIN-003 | Submit an incorrect password | Display the invalid-credentials message and remain unauthenticated. | Observed behavior matched the expected result. | PASS |
| TC-LOGIN-004 | Submit an empty username | Display the required-username validation message. | Observed behavior matched the expected result. | PASS |
| TC-LOGIN-005 | Submit an empty password | Display the required-password validation message. | Observed behavior matched the expected result. | PASS |
| TC-LOGIN-006 | Submit both login fields empty | Display required-field validation and remain on the login page. | Observed behavior matched the expected result. | PASS |
| TC-LOGIN-007 | Log in with the locked-out account | Reject login with a locked-out message. | Observed behavior matched the expected result. | PASS |
| TC-LOGIN-008 | Authenticate the problem_user account | Allow login to inventory; characterize account behavior separately from standard_user. | Observed behavior matched the expected result. | PASS |
| TC-LOGIN-009 | Authenticate the performance_glitch_user account | Allow login and inventory rendering within the extended explicit wait. | Observed behavior matched the expected result. | PASS |
| TC-LOGIN-010 | Authenticate the error_user account | Allow login to inventory; do not assume identical downstream behavior. | Observed behavior matched the expected result. | PASS |
| TC-LOGIN-011 | Authenticate the visual_user account | Allow login to inventory; characterize visual behavior separately. | Observed behavior matched the expected result. | PASS |
| TC-LOGIN-012 | Verify password field masks entered content | Password input is rendered as a password-type field. | Observed behavior matched the expected result. | PASS |
| TC-LOGIN-013 | Dismiss a login validation message | Close the visible login error message. | Observed behavior matched the expected result. | PASS |

## Product Inventory

| ID | Scenario | Expected result | Actual result | Status |
|---|---|---|---|---|
| TC-PROD-001 | Verify inventory page is displayed | Products title and inventory route are visible. | Observed behavior matched the expected result. | PASS |
| TC-PROD-002 | Verify product count | Exactly six standard SauceDemo products are displayed. | Observed behavior matched the expected result. | PASS |
| TC-PROD-003 | Verify product names | All six documented product names are visible. | Observed behavior matched the expected result. | PASS |
| TC-PROD-004 | Verify product prices | Displayed prices match the expected catalog values and are positive. | Observed behavior matched the expected result. | PASS |
| TC-PROD-005 | Open product details | Detail page shows the selected product name, price, and description; Back returns to inventory. | Observed behavior matched the expected result. | PASS |
| TC-PROD-006 | Add one product to the cart | Cart badge becomes 1 and the product action changes to Remove. | Observed behavior matched the expected result. | PASS |
| TC-PROD-007 | Add multiple products to the cart | Cart badge reflects the two selected products. | Observed behavior matched the expected result. | PASS |
| TC-PROD-008 | Remove an item from inventory | Cart badge clears and the product action returns to Add to cart. | Observed behavior matched the expected result. | PASS |
| TC-PROD-009 | Sort products A to Z | Product names are in ascending alphabetical order. | Observed behavior matched the expected result. | PASS |
| TC-PROD-010 | Sort products Z to A | Product names are in descending alphabetical order. | Observed behavior matched the expected result. | PASS |
| TC-PROD-011 | Sort products by price low to high | Displayed prices are in ascending numeric order. | Observed behavior matched the expected result. | PASS |
| TC-PROD-012 | Sort products by price high to low | Displayed prices are in descending numeric order. | Observed behavior matched the expected result. | PASS |
| TC-PROD-013 | Verify default alphabetical sort option | Selecting the default A-to-Z option yields alphabetical product names. | Observed behavior matched the expected result. | PASS |
| TC-PROD-014 | Verify product images and alternative text | Six visible product image elements have non-empty alternative text. | Observed behavior matched the expected result. | PASS |
| TC-PROD-015 | Verify cart badge on cart page | The selected-item badge remains visible with count 1. | Observed behavior matched the expected result. | PASS |
| TC-PROD-016 | Use browser Back from product details | Browser Back returns to the inventory list and retains the selected product. | Observed behavior matched the expected result. | PASS |

## Shopping Cart

| ID | Scenario | Expected result | Actual result | Status |
|---|---|---|---|---|
| TC-CART-001 | Open the shopping cart | Cart page title is Your Cart. | Observed behavior matched the expected result. | PASS |
| TC-CART-002 | Verify selected product name | The selected product name appears in the cart. | Observed behavior matched the expected result. | PASS |
| TC-CART-003 | Verify selected product price | The cart price matches the inventory price. | Observed behavior matched the expected result. | PASS |
| TC-CART-004 | Verify cart item quantity | Each selected line item has quantity 1. | Observed behavior matched the expected result. | PASS |
| TC-CART-005 | Remove one product from the cart | The removed product no longer appears in cart lines. | Observed behavior matched the expected result. | PASS |
| TC-CART-006 | Remove all products from the cart | Cart contains no product line items after both removals. | Observed behavior matched the expected result. | PASS |
| TC-CART-007 | Continue shopping from cart | Continue Shopping returns to inventory. | Observed behavior matched the expected result. | PASS |
| TC-CART-008 | Proceed from cart to checkout | Checkout step one opens. | Observed behavior matched the expected result. | PASS |
| TC-CART-009 | Verify empty cart state | No line items or cart badge are displayed for a new session. | Observed behavior matched the expected result. | PASS |
| TC-CART-010 | Verify multiple cart lines | Two selected products appear once each in the cart. | Observed behavior matched the expected result. | PASS |

## Checkout Information

| ID | Scenario | Expected result | Actual result | Status |
|---|---|---|---|---|
| TC-CHK-001 | Submit valid customer information | Checkout overview opens. | Observed behavior matched the expected result. | PASS |
| TC-CHK-002 | Leave first name empty | Display First Name is required and remain on checkout step one. | Observed behavior matched the expected result. | PASS |
| TC-CHK-003 | Leave last name empty | Display Last Name is required and remain on checkout step one. | Observed behavior matched the expected result. | PASS |
| TC-CHK-004 | Leave postal code empty | Display Postal Code is required and remain on checkout step one. | Observed behavior matched the expected result. | PASS |
| TC-CHK-005 | Submit all customer fields empty | Display the first required-field error and remain on step one. | Observed behavior matched the expected result. | PASS |
| TC-CHK-006 | Submit a numeric postal code | Numeric postal code is accepted and overview opens. | Observed behavior matched the expected result. | PASS |
| TC-CHK-007 | Submit an alphanumeric postal code | Alphanumeric postal code is accepted and overview opens. | Observed behavior matched the expected result. | PASS |
| TC-CHK-008 | Submit long customer names | Fifty-character names are accepted and overview opens. | Observed behavior matched the expected result. | PASS |
| TC-CHK-009 | Cancel checkout information | Cancel returns to the cart page. | Observed behavior matched the expected result. | PASS |

## Checkout Overview

| ID | Scenario | Expected result | Actual result | Status |
|---|---|---|---|---|
| TC-OVR-001 | Verify selected items in order summary | Both selected product names appear in the summary. | Observed behavior matched the expected result. | PASS |
| TC-OVR-002 | Verify single-item subtotal | Displayed subtotal equals the catalog price of the selected item. | Observed behavior matched the expected result. | PASS |
| TC-OVR-003 | Verify tax calculation | Tax equals 8 percent of subtotal rounded to two decimal places. | Observed behavior matched the expected result. | PASS |
| TC-OVR-004 | Verify final total calculation | Total equals subtotal plus tax. | Observed behavior matched the expected result. | PASS |
| TC-OVR-005 | Cancel from checkout overview | Cancel returns to inventory. | Observed behavior matched the expected result. | PASS |
| TC-OVR-006 | Finish the order | Completion page opens after Finish. | Observed behavior matched the expected result. | PASS |
| TC-OVR-007 | Verify multiple-item subtotal | Subtotal equals the sum of both catalog prices. | Observed behavior matched the expected result. | PASS |
| TC-OVR-008 | Verify summary items match selection | Summary displays the two selected item names. | Observed behavior matched the expected result. | PASS |

## Order Completion and Logout

| ID | Scenario | Expected result | Actual result | Status |
|---|---|---|---|---|
| TC-ORD-001 | Complete a successful transaction | Checkout completion page is displayed. | Observed behavior matched the expected result. | PASS |
| TC-ORD-002 | Verify order confirmation message | Thank-you header and dispatch message are visible. | Observed behavior matched the expected result. | PASS |
| TC-ORD-003 | Return home after order completion | Back Home returns to the inventory list. | Observed behavior matched the expected result. | PASS |
| TC-ORD-004 | Log out from inventory | Logout returns to the login page. | Observed behavior matched the expected result. | PASS |
| TC-ORD-005 | Attempt direct inventory access after logout | Unauthenticated user is redirected to login. | Observed behavior matched the expected result. | PASS |
| TC-ORD-006 | Verify logout link in navigation menu | Menu opens and exposes a visible Logout link. | Observed behavior matched the expected result. | PASS |
| TC-ORD-007 | Log out after completing an order | After Back Home, logout returns to login. | Observed behavior matched the expected result. | PASS |
| TC-ORD-008 | Refresh the unauthenticated login page | Login fields remain available and no authenticated route is shown. | Observed behavior matched the expected result. | PASS |
