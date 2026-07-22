# Selenium Pytest POM Framework

A comprehensive Python test automation framework built with Selenium, Pytest, and Page Object Model (POM) pattern.

## 📚 Learning Phases

### Phase 1: Selenium Basics ✅ (Complete)
Mastering all fundamental Selenium WebDriver operations:
- Locators (ID, Name, Class, CSS, XPath)
- Explicit Waits
- Navigation
- Web Elements (click, send_keys, clear)
- Dropdowns
- Alerts (simple, confirm, prompt)
- Frames & iFrames
- Windows & Tabs
- Checkboxes & Radio Buttons
- File Upload
- Mouse Actions (hover, right-click, drag-drop)
- Keyboard Actions (shortcuts, tab, enter)
- JavaScript Executor
- Screenshots
- Cookies

### Phase 2: Pytest Features ✅ (Complete)
Professional test framework features:
- Fixtures (setup/teardown)
- Parametrization (data-driven tests)
- Markers (smoke, regression)
- conftest.py (shared fixtures)
- HTML Reports

### Phase 3: Production POM Framework ✅ (Complete)
Enterprise-grade test automation:
- Page Object Model (BasePage, LoginPage, DashboardPage, CartPage, CheckoutPage)
- Allure reporting with screenshots
- Parallel execution (pytest-xdist)
- Cross-browser support (Chrome, Firefox, Edge)
- 10 end-to-end test scenarios
- CI/CD ready

## 🛠️ Tech Stack
- Python 3.14
- Selenium 4.46
- Pytest 9.1
- Allure 2.16
- webdriver-manager 4.0

## 🚀 How to Run

```bash
# Activate virtual environment
venv\Scripts\activate

# Run all Phase 3 tests
cd phase3_framework
pytest tests/ -v

# Run with parallel execution
pytest tests/ -v -n auto

# Run only smoke tests
pytest tests/ -v -m smoke

# Generate Allure report
pytest tests/ -v --alluredir=reports/allure-results