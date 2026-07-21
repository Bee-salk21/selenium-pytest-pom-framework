from selenium import webdriver
from selenium.webdriver.common.by import By
import os


def test_full_page_screenshot():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/")
    
    # Create screenshots directory if not exists
    screenshot_dir = "phase1_basics/screenshots"
    os.makedirs(screenshot_dir, exist_ok=True)
    
    # Take full page screenshot
    screenshot_path = os.path.join(screenshot_dir, "full_page.png")
    driver.save_screenshot(screenshot_path)
    
    # Verify file was created
    assert os.path.exists(screenshot_path)
    assert os.path.getsize(screenshot_path) > 0
    
    driver.quit()


def test_element_screenshot():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/login")
    
    screenshot_dir = "phase1_basics/screenshots"
    os.makedirs(screenshot_dir, exist_ok=True)
    
    # Take screenshot of specific element
    login_form = driver.find_element(By.ID, "login")
    screenshot_path = os.path.join(screenshot_dir, "login_form.png")
    login_form.screenshot(screenshot_path)
    
    # Verify file was created
    assert os.path.exists(screenshot_path)
    assert os.path.getsize(screenshot_path) > 0
    
    driver.quit()


def test_screenshot_as_bytes():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/")
    
    # Get screenshot as PNG bytes (useful for attaching to reports)
    png_bytes = driver.get_screenshot_as_png()
    
    # Verify it's valid PNG (starts with PNG magic bytes)
    assert png_bytes[:4] == b'\x89PNG'
    
    driver.quit()


def test_screenshot_on_condition():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/login")
    
    screenshot_dir = "phase1_basics/screenshots"
    os.makedirs(screenshot_dir, exist_ok=True)
    
    # Take screenshot before login
    driver.save_screenshot(os.path.join(screenshot_dir, "before_login.png"))
    
    # Perform login
    driver.find_element(By.ID, "username").send_keys("tomsmith")
    driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
    driver.find_element(By.CLASS_NAME, "radius").click()
    
    # Take screenshot after login
    driver.save_screenshot(os.path.join(screenshot_dir, "after_login.png"))
    
    # Verify both screenshots exist
    assert os.path.exists(os.path.join(screenshot_dir, "before_login.png"))
    assert os.path.exists(os.path.join(screenshot_dir, "after_login.png"))
    
    driver.quit()