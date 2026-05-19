# AI UI-UX Generator: Automation Testing Guide

This document serves as a complete guide to the Selenium + Pytest automation framework built for the AI UI-UX Generator. It explains the architecture, the specific pages and tests created, and provides a step-by-step guide on how to execute them against any environment.

## 🏗️ Architecture Overview

We use the **Page Object Model (POM)** design pattern. This means we separate the code that finds web elements (locators) from the code that tests the logic (assertions).
- **`/pages`**: Contains the blueprints for interacting with the website.
- **`/tests`**: Contains the actual test scenarios.
- **`conftest.py`**: A special Pytest file that automatically manages the Chrome browser startup and teardown.

---

## 📑 Page Objects Explained

Page objects represent the physical screens of the application.

### 1. `base_page.py`
**The Foundation.** This is the parent class for all pages. Instead of writing raw Selenium code in every file, this page handles the heavy lifting.
- **Why it exists:** To prevent flaky tests. It contains functions like `click()` and `type_text()` which automatically use `WebDriverWait` to ensure an element is fully loaded on the screen before interacting with it.

### 2. `auth_page.py`
**The Login Screen.** This represents the Firebase Authentication page.
- **Locators:** Identifies the Email input box, Password input box, Submit button, and the red Error Toast.
- **Actions:** 
  - `login(email, password)`: Automates the keystrokes to type in credentials and hits submit.
  - `get_error_message()`: Reads the text from the Firebase error popup.

### 3. `home_page.py`
**The Dashboard.** This represents the main UI generation interface.
- **Actions:** Currently contains `get_page_title()` to verify the user has successfully arrived at the main application.

---

## 🧪 Test Cases Explained

These are the actual scripts that execute the testing logic and pass/fail depending on the outcome.

### 1. `test_auth.py`
Handles all authentication flows.
* **`test_invalid_login_shows_error`**
  * **What it does:** Submits entirely fake credentials (`fakeuser123@example.com`).
  * **What it checks:** It explicitly waits for the UI to display the red error banner and asserts that the text contains "Authentication failed" or "invalid". It proves Firebase security is active.
* **`test_successful_login_redirects`**
  * **What it does:** Submits valid, registered credentials.
  * **What it checks:** It proves that upon successful login, the application physically redirects the browser away from the `/auth` URL to the main dashboard.

### 2. `test_home.py`
* **`test_site_loads_successfully`**
  * **What it does:** Simply navigates to the base URL.
  * **What it checks:** Reads the browser tab title and ensures it is not blank. It proves the React application actually mounted and didn't crash on load (preventing the "White Screen of Death").

---

## 🚀 Step-by-Step Execution Guide

Follow these steps to run the automation suite against your live external server.

### Step 1: Open Terminal and Navigate
Open your terminal and navigate to the automation directory:
```bash
cd ~/Desktop/intern/gen-ui/automation-tests
```

### Step 2: Activate the Virtual Environment
Activate the isolated Python environment where Selenium and Pytest are installed:
```bash
source venv/bin/activate
```
*(You should see `(venv)` appear at the prefix of your terminal prompt).*

### Step 3: Configure Your Test Account (Optional but Recommended)
For the successful login test to pass, you need a real account.
1. Open `tests/test_auth.py` in your code editor.
2. Change `TEST_EMAIL` and `TEST_PASSWORD` to a valid account registered on your Firebase instance.
3. Save the file.

### Step 4: Run the Tests
You can run the tests and dynamically point them to your external IP (`http://34.44.124.140/`) using the custom `--url` flag we built.

**To run ALL tests:**
```bash
pytest --url="http://34.44.124.140"
```

**To run ONLY the Authentication tests:**
```bash
pytest tests/test_auth.py --url="http://34.44.124.140"
```

**To run tests visibly with console printouts:**
*(The `-s -v` flags show detailed logs and print statements in the terminal).*
```bash
pytest -s -v --url="http://34.44.124.140"
```

### Step 5: View the Report
Once the execution finishes, Pytest will automatically generate a clean HTML report. You can open this file in your browser to see a detailed breakdown of passes and failures:
```bash
open report.html
```
