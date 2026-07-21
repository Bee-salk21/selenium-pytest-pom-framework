from selenium import webdriver
from selenium.webdriver.common.by import By
import time


def test_find_by_id():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/login")
    
    # Find element by ID
    username_field = driver.find_element(By.ID, "username")
    
    # Type something to prove we found it
    username_field.send_keys("tomsmith")
    
    # Wait so you can see it
    time.sleep(2)
    
    driver.quit()


def test_find_by_name():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/login")
    
    # Find element by NAME
    password_field = driver.find_element(By.NAME, "password")
    
    # Type something
    password_field.send_keys("SuperSecretPassword!")
    
    time.sleep(2)
    driver.quit()


def test_find_by_class_name():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/login")
    
    # Find element by CLASS_NAME
    # The login button has class="radius"
    login_button = driver.find_element(By.CLASS_NAME, "radius")
    
    # Click it
    login_button.click()
    
    time.sleep(2)
    driver.quit()


def test_find_by_link_text():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/")
    
    # Find link by exact text
    form_auth_link = driver.find_element(By.LINK_TEXT, "Form Authentication")
    
    # Click it
    form_auth_link.click()
    
    time.sleep(2)
    driver.quit()


def test_find_by_css_selector():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/login")
    
    # CSS Selector: #username means "element with id=username"
    username_field = driver.find_element(By.CSS_SELECTOR, "#username")
    username_field.send_keys("css_selector_user")
    
    time.sleep(2)
    driver.quit()


def test_find_by_xpath():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/login")
    
    # XPath: //input[@id='username'] means "input tag with id attribute = username"
    username_field = driver.find_element(By.XPATH, "//input[@id='username']")
    username_field.send_keys("xpath_user")
    
    time.sleep(2)
    driver.quit()