from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_send_keys_and_clear():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/login")
    
    username = driver.find_element(By.ID, "username")
    
    # Type text
    username.send_keys("tomsmith")
    assert username.get_attribute("value") == "tomsmith"
    
    # Clear text
    username.clear()
    assert username.get_attribute("value") == ""
    
    driver.quit()


def test_click_element():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/login")
    
    # Enter credentials
    driver.find_element(By.ID, "username").send_keys("tomsmith")
    driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
    
    # Click login button
    login_btn = driver.find_element(By.CLASS_NAME, "radius")
    login_btn.click()
    
    # Wait for success message
    success = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CLASS_NAME, "flash"))
    )
    
    assert "You logged into a secure area!" in success.text
    
    driver.quit()


def test_element_states():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/dynamic_controls")
    
    # Find the checkbox (initially enabled)
    checkbox = driver.find_element(By.XPATH, "//input[@type='checkbox']")
    
    # Check initial state
    assert checkbox.is_displayed() is True
    assert checkbox.is_enabled() is True
    assert checkbox.is_selected() is False  # Not checked initially
    
    # Click to select
    checkbox.click()
    assert checkbox.is_selected() is True
    
    # Click to unselect
    checkbox.click()
    assert checkbox.is_selected() is False
    
    driver.quit()


def test_get_text_and_attribute():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/login")
    
    # Get text of the heading
    heading = driver.find_element(By.XPATH, "//h2")
    assert "Login Page" in heading.text
    
    # Get attribute of a button
    login_btn = driver.find_element(By.CLASS_NAME, "radius")
    btn_type = login_btn.get_attribute("type")
    assert btn_type == "submit"
    
    # Get CSS property
    btn_color = login_btn.value_of_css_property("background-color")
    assert btn_color is not None  # Just verify it returns something
    
    driver.quit()