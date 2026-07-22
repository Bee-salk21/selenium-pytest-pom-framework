import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By


# This is a FIXTURE - it runs before each test that uses it
@pytest.fixture
def driver():
    print("\n[SETUP] Opening browser...")
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/login")
    
    yield driver  # This gives the driver to the test
    
    print("\n[TEARDOWN] Closing browser...")
    driver.quit()


# This test USES the fixture - just pass 'driver' as parameter
def test_login_with_fixture(driver):
    # 'driver' is already opened and on login page!
    driver.find_element(By.ID, "username").send_keys("tomsmith")
    driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
    driver.find_element(By.CLASS_NAME, "radius").click()
    
    assert "secure" in driver.current_url


# Another test using the same fixture
def test_login_page_title_with_fixture(driver):
    # 'driver' is fresh - new browser, new login page
    # The page title is "The Internet" not "Login Page"
    assert "The Internet" in driver.title


# Third test - same fixture, fresh browser each time
def test_username_field_exists_with_fixture(driver):
    username = driver.find_element(By.ID, "username")
    assert username.is_displayed()