# AI UI Generator Test Suite

End-to-end (E2E) automation testing framework for the AI UI Generator platform. 
Built using Python, Pytest, and Selenium WebDriver, applying the Page Object Model (POM) pattern.

## Setup

1. **Clone and install dependencies**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

2. **Environment Variables**
   Create a `.env` file based on the example:
   ```bash
   cp .env.example .env
   ```
   Add your test credentials to `.env`.

3. **Install Allure (Optional)**
   Required only for generating interactive reports.
   ```bash
   brew install allure
   ```

## Running Tests

By default, tests run against `http://34.44.124.140` in headless mode.

Run the full suite:
```bash
pytest
```

Run a specific test file:
```bash
pytest tests/test_e2e.py
```

Override the target URL:
```bash
pytest --url=http://localhost:5173
```

To run tests visibly (non-headless), remove `--headless=new` from `tests/conftest.py`.

## Reports

Pytest automatically generates a basic HTML report and raw Allure results.

- **Basic report**: Open `report.html` in your browser.
- **Allure report**: Run `allure serve allure-results` to view the interactive dashboard. (Auto-captures screenshots on failure).

## Architecture

- `pages/`: Page Object classes (locators and interactions).
- `tests/`: Pytest scripts asserting application state.
- `conftest.py`: Global fixtures for WebDriver setup and hook implementations (e.g., failure screenshots).
