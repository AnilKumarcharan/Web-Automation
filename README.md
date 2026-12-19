# Playwright Web Automation

This project contains browser-based UI tests for the [SauceDemo](https://www.saucedemo.com/) shopping site, written in Python with Playwright and pytest.

## What is used

- **Python** for the test code.
- **Playwright** to drive Chromium and locate/inspect page elements.
- **pytest** to discover, run, parameterize, and report test cases.
- **pytest-playwright** to provide browser and page fixtures.
- **pytest-html** to create a shareable HTML test report.
- **Page Object Model** classes in `login_page.py` and `inventory_page.py` to keep page locators and actions separate from test assertions.

The active UI tests cover valid and invalid login, product listing, adding a product to the cart, and logging out. `test_api.py` currently contains commented-out examples, so it does not contribute active API tests to the results below.

## Setup

From the project directory, create and activate a virtual environment, install dependencies, and install the Chromium browser used by Playwright:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m playwright install chromium
```

If PowerShell prevents virtual-environment activation, run the commands using the Python executable at `.venv\Scripts\python.exe` instead.

## Run the tests

Run the complete test suite from the project root:

```powershell
python -m pytest
```

Run one test file, or select tests by name:

```powershell
python -m pytest test_login.py
python -m pytest -k cart
```

The pytest configuration enables verbose output and prints captured output directly. A successful run ends with a summary such as `8 passed`.

## View test results

To save a standalone HTML report, run:

```powershell
python -m pytest --html=report.html --self-contained-html
```

Open `report.html` in a browser to see the test summary, individual test outcomes, and captured details. This command replaces the existing `report.html` file.

## Latest test results

| Area | Coverage |
| --- | --- |
| Login | Valid login for two users; invalid credentials and missing username/password |
| Inventory | Product count, add-to-cart badge, and logout |
| API | No active tests; examples in `test_api.py` are commented out |

Latest run: **8 passed, 1 warning** (Python 3.14.7, Windows; Chromium). The warning is from pytest-playwright about a deprecated fixture pattern. UI tests need internet access to reach SauceDemo.
