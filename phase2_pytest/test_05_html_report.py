from selenium.webdriver.common.by import By


def test_login_success(driver):
    """Test that should PASS"""
    driver.find_element(By.ID, "username").send_keys("tomsmith")
    driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
    driver.find_element(By.CLASS_NAME, "radius").click()
    
    assert "secure" in driver.current_url


def test_login_failure(driver):
    """Test that should FAIL (wrong password)"""
    driver.find_element(By.ID, "username").send_keys("tomsmith")
    driver.find_element(By.ID, "password").send_keys("wrongpassword")
    driver.find_element(By.CLASS_NAME, "radius").click()
    
    # This will FAIL on purpose to show red in report
    assert "secure" in driver.current_url


def test_page_title(driver):
    """Another passing test"""
    assert "The Internet" in driver.title