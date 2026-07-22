import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/login")
    yield driver
    driver.quit()


# Run SAME test with 3 different valid users
@pytest.mark.parametrize("username,password", [
    ("tomsmith", "SuperSecretPassword!"),
])
def test_valid_login(driver, username, password):
    driver.find_element(By.ID, "username").send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.CLASS_NAME, "radius").click()
    
    assert "secure" in driver.current_url


# Run SAME test with 3 different INVALID credentials
@pytest.mark.parametrize("username,password,expected_error", [
    ("wronguser", "wrongpass", "Your username is invalid!"),
    ("tomsmith", "wrongpass", "Your password is invalid!"),
    ("", "", "Your username is invalid!"),
])
def test_invalid_login(driver, username, password, expected_error):
    driver.find_element(By.ID, "username").send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.CLASS_NAME, "radius").click()
    
    error_msg = driver.find_element(By.ID, "flash").text
    assert expected_error in error_msg


# Parametrize with different page titles
@pytest.mark.parametrize("link_text,expected_title", [
    ("Form Authentication", "The Internet"),
    ("Checkboxes", "The Internet"),
    ("Dropdown", "The Internet"),
])
def test_page_titles(driver, link_text, expected_title):
    # Go to home page first
    driver.get("https://the-internet.herokuapp.com/")
    
    # Click link
    driver.find_element(By.LINK_TEXT, link_text).click()
    
    # Verify title
    assert expected_title in driver.title