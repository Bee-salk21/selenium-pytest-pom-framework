from selenium.webdriver.common.by import By


def test_login_with_shared_fixture(driver):
    """Uses 'driver' fixture from conftest.py automatically!"""
    driver.find_element(By.ID, "username").send_keys("tomsmith")
    driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
    driver.find_element(By.CLASS_NAME, "radius").click()
    
    assert "secure" in driver.current_url


def test_title_with_shared_fixture(driver):
    """Also uses 'driver' from conftest.py"""
    assert "The Internet" in driver.title