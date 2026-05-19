# AI UI Generator — Automation Test Suite

> A professional-grade UI automation framework built with **Python**, **Selenium 4**, and **Pytest** using the **Page Object Model** design pattern. Tests run against the live deployment at `http://34.44.124.140`.

---

## 🗂️ Project Structure

```
automation-tests/
├── pages/                  # Page Object Model classes
│   ├── base_page.py        # Base class with shared browser actions
│   ├── auth_page.py        # Login & Registration page
│   └── home_page.py        # Dashboard / Chat page
│
├── tests/                  # Test scripts
│   ├── conftest.py         # Pytest fixtures (browser setup, screenshot on failure)
│   ├── test_auth.py        # Authentication tests (login, invalid credentials)
│   ├── test_e2e.py         # End-to-end flow (login → generate UI → verify)
│   ├── test_navigation.py  # Sidebar navigation tests (Gallery, History, Tester…)
│   └── test_home.py        # Homepage smoke test
│
├── screenshots/            # Auto-captured on test failure
├── allure-results/         # Allure raw data (generated after running tests)
├── .env                    # 🔒 Secrets — NOT committed to Git
├── .env.example            # Template for required environment variables
├── pytest.ini              # Pytest configuration
├── requirements.txt        # Python dependencies
├── LEARN_AUTOMATION.md     # Complete beginner guide to this framework
└── TESTING_GUIDE.md        # Quick reference for running tests
```

---

## ✅ Test Coverage

| Test File | What It Tests |
|---|---|
| `test_auth.py` | Invalid login (parametrized), successful login redirect |
| `test_e2e.py` | Full user journey: login → click quick-start card → submit prompt → verify AI output |
| `test_navigation.py` | Sidebar links route to correct pages (Gallery, Inspector, History, Tester) |
| `test_home.py` | Site loads correctly with the right page title |

---

## 🚀 Getting Started

### Prerequisites
- Python 3.10+
- Google Chrome installed
- [Allure CLI](https://allurereport.org/docs/) for reports: `brew install allure`

### 1. Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
cd YOUR_REPO_NAME
```

### 2. Create and activate a virtual environment
```bash
python3 -m venv venv
source venv/bin/activate      # macOS / Linux
# OR
venv\Scripts\activate         # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up your environment variables
```bash
cp .env.example .env
# Open .env and fill in your credentials
```

### 5. Run the tests
```bash
pytest
```

---

## 📊 Viewing Reports

### Simple HTML Report
After running tests, open `report.html` in your browser:
```bash
open report.html    # macOS
```

### Allure Interactive Dashboard
```bash
allure serve allure-results
```
Press `Ctrl+C` to stop the server.

---

## ⚙️ Configuration

### Run against a different URL
```bash
pytest --url=http://localhost:5173
```

### Run a specific test file
```bash
pytest tests/test_e2e.py
```

### Run with visible browser (non-headless)
Comment out the `--headless=new` line in `tests/conftest.py`, then run:
```bash
pytest -s -v tests/test_e2e.py
```

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| Python 3.12 | Programming language |
| Selenium 4 | Browser automation (auto-manages ChromeDriver) |
| Pytest | Test runner and reporting |
| pytest-html | Simple HTML report generation |
| allure-pytest | Rich interactive test dashboards |
| python-dotenv | Secure credential management from `.env` |

---

## 📖 Learning Resources

- **`LEARN_AUTOMATION.md`** — A complete beginner's textbook covering every line of this codebase, Selenium concepts, XPath/CSS selectors, waiting strategies, and more.
- **`TESTING_GUIDE.md`** — Quick reference card for common commands.

---

## 🔒 Security Note

The `.env` file containing credentials is listed in `.gitignore` and will **never** be committed. Use `.env.example` as a template.
