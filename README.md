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

### Phase 2: Pytest Features 🔄 (In Progress)
Professional test framework features using pytest.

### Phase 3: Production POM Framework 🔄 (In Progress)
Complete Page Object Model framework with reporting, CI/CD, and Docker.

## 🛠️ Tech Stack
- Python 3.14
- Selenium 4.46
- Pytest 9.1
- Chrome WebDriver

## 🚀 How to Run

```bash
# Activate virtual environment
venv\Scripts\activate

# Run all Phase 1 tests
pytest phase1_basics/ -v

# Run specific module
pytest phase1_basics/test_01_locators.py -v