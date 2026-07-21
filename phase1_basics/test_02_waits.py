from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_explicit_wait_for_hidden_element():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/dynamic_loading/1")
    
    # Click the Start button
    start_button = driver.find_element(By.XPATH, "//button[text()='Start']")
    start_button.click()
    
    # Wait up to 10 seconds for "Hello World!" to appear
    hello_text = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "finish"))
    )
    
    assert hello_text.text == "Hello World!"
    
    driver.quit()


def test_explicit_wait_for_button_clickable():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/dynamic_controls")
    
    # Click "Enable" button
    enable_button = driver.find_element(By.XPATH, "//button[text()='Enable']")
    enable_button.click()
    
    # Wait for the input field to become enabled (clickable)
    input_field = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//input[@type='text']"))
    )
    
    # Type something to prove it's enabled
    input_field.send_keys("Now I can type!")
    
    driver.quit()


def test_explicit_wait_for_text_in_element():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/dynamic_loading/2")
    
    # Click the Start button
    start_button = driver.find_element(By.XPATH, "//button[text()='Start']")
    start_button.click()
    
    # Wait for specific text to appear in the element
    hello_text = WebDriverWait(driver, 10).until(
        EC.text_to_be_present_in_element((By.ID, "finish"), "Hello World!")
    )
    
    # Since text_to_be_present_in_element returns True/False, we verify the element is visible
    finish_element = driver.find_element(By.ID, "finish")
    assert finish_element.is_displayed()
    
    driver.quit()