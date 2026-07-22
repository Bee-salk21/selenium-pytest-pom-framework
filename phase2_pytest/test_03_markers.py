import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/login")
    yield driver
    driver.quit()


@pytest.mark.smoke
def test_login_page_loads(driver):
    """Quick check: does login page load?"""
    assert "The Internet" in driver.title


@pytest.mark.smoke
def test_username_field_visible(driver):
    """Quick check: is username field there?"""
    username = driver.find_element(By.ID, "username")
    assert username.is_displayed()


@pytest.mark.regression
def test_valid_login(driver):
    """Full test: login with valid credentials"""
    driver.find_element(By.ID, "username").send_keys("tomsmith")
    driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
    driver.find_element(By.CLASS_NAME, "radius").click()
    
    assert "secure" in driver.current_url


@pytest.mark.regression
def test_invalid_login(driver):
    """Full test: login with invalid credentials"""
    driver.find_element(By.ID, "username").send_keys("wrong")
    driver.find_element(By.ID, "password").send_keys("wrong")
    driver.find_element(By.CLASS_NAME, "radius").click()
    
    error = driver.find_element(By.ID, "flash")
    assert "invalid" in error.text.lower()


@pytest.mark.skip(reason="Feature not implemented yet")
def test_forgot_password(driver):
    """Skip this test - feature not ready"""
    # This test will be SKIPPED
    pass


@pytest.mark.xfail(reason="Known bug: title says 'Login' instead of 'The Internet'")
def test_known_bug_example(driver):
    """Expected to fail - known issue"""
    # This will FAIL but won't break the build
    assert "Login Page" in driver.title  # Wrong assertion on purpose