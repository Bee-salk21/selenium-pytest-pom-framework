from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_simple_alert_accept():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/javascript_alerts")
    
    # Click button that triggers simple alert
    driver.find_element(By.XPATH, "//button[text()='Click for JS Alert']").click()
    
    # Switch to alert and accept
    alert = driver.switch_to.alert
    alert_text = alert.text
    assert alert_text == "I am a JS Alert"
    
    alert.accept()
    
    # Verify result message
    result = driver.find_element(By.ID, "result")
    assert "You successfully clicked an alert" in result.text
    
    driver.quit()


def test_confirm_alert_dismiss():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/javascript_alerts")
    
    # Click button that triggers confirm alert
    driver.find_element(By.XPATH, "//button[text()='Click for JS Confirm']").click()
    
    # Switch to alert and dismiss (Cancel)
    alert = driver.switch_to.alert
    assert alert.text == "I am a JS Confirm"
    
    alert.dismiss()
    
    # Verify result message for cancel
    result = driver.find_element(By.ID, "result")
    assert "You clicked: Cancel" in result.text
    
    driver.quit()


def test_prompt_alert_send_keys():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/javascript_alerts")
    
    # Click button that triggers prompt alert
    driver.find_element(By.XPATH, "//button[text()='Click for JS Prompt']").click()
    
    # Switch to alert, type text, and accept
    alert = driver.switch_to.alert
    assert alert.text == "I am a JS prompt"
    
    alert.send_keys("Hello Selenium!")
    alert.accept()
    
    # Verify result message contains our text
    result = driver.find_element(By.ID, "result")
    assert "Hello Selenium!" in result.text
    
    driver.quit()