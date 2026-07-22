import pytest
from selenium import webdriver


@pytest.fixture
def driver():
    """Shared fixture - available to ALL test files in phase2_pytest/"""
    print("\n[SETUP] Opening browser from conftest...")
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/login")
    yield driver
    print("\n[TEARDOWN] Closing browser from conftest...")
    driver.quit()