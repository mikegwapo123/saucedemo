# Project Overview

## Identification

- **Title:** Design and Implementation of an Automated Software Testing Framework Using Python, Pytest, and Selenium WebDriver: A Case Study of the SauceDemo E-Commerce Application
- **Prepared by:** Mike A. Lindayao
- **Course:** IT-TESTQUA31 – Testing & Quality Assurance
- **Academic year / year level:** 2025–2026 / 3rd Year
- **Section:** BSIT-3B
- **Instructor named in the guideline:** Mr. Joie Velasco
- **System under test:** https://www.saucedemo.com/

## Purpose

The project demonstrates the software-testing lifecycle on SauceDemo, a public e-commerce training application. Automated browser tests exercise user-visible behavior and validate outcomes instead of depending on fixed delays or internal application code.

## Objectives

1. Apply functional, positive, negative, UI, boundary, and regression testing.
2. Organize Selenium interactions with Page Object Model classes.
3. Use Pytest fixtures, parametrization, assertions, and explicit waits.
4. Cover the six modules required by the instructor: login, inventory, cart, checkout information, checkout overview, and order completion/logout.
5. Capture failure evidence and generate machine-readable and HTML reports.
6. Separate automation/environment failures from confirmed application defects.

## Scope and approach

The 64-case suite uses official public SauceDemo accounts. `standard_user` drives expected shopping and checkout flows. The locked-out account is tested for its expected rejection. The other special accounts are used only for controlled login characterization; tests do not assume their post-login behavior is identical to the standard account.

The framework defaults to Chrome and headless operation for repeatability. Firefox is configurable if a compatible browser is installed. Selenium Manager discovers the matching driver.

## Deliverables

Source code, 64 documented cases, project and test-plan documentation, actual Pytest results, HTML and JUnit reports, screenshots, a verified-defect log, and a PowerPoint presentation with speaker notes are included in this submission.
