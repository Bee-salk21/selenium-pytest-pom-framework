from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains


def test_send_keys_enter():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/login")
    
    # Type username and press Enter instead of clicking login
    username = driver.find_element(By.ID, "username")
    username.send_keys("tomsmith")
    
    password = driver.find_element(By.ID, "password")
    password.send_keys("SuperSecretPassword!" + Keys.ENTER)
    
    # Verify login succeeded
    assert "secure" in driver.current_url
    
    driver.quit()


def test_select_all_text():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/login")
    
    username = driver.find_element(By.ID, "username")
    username.send_keys("test_text")
    
    # Select all text with Ctrl+A
    ActionChains(driver).key_down(Keys.CONTROL).send_keys("a").key_up(Keys.CONTROL).perform()
    
    # Type new text to replace selected text
    username.send_keys("replaced_text")
    
    # Verify text was replaced
    assert username.get_attribute("value") == "replaced_text"
    
    driver.quit()


def test_tab_between_fields():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/login")
    
    username = driver.find_element(By.ID, "username")
    username.send_keys("tomsmith")
    
    # Press Tab to move focus to password field
    username.send_keys(Keys.TAB)
    
    # Verify password field is now focused (active element)
    active_element = driver.switch_to.active_element
    assert active_element.get_attribute("id") == "password"
    
    # Type password
    active_element.send_keys("SuperSecretPassword!")
    
    driver.quit()


def test_copy_paste():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/login")
    
    username = driver.find_element(By.ID, "username")
    username.send_keys("copy_me")
    
    # Select all
    ActionChains(driver).key_down(Keys.CONTROL).send_keys("a").key_up(Keys.CONTROL).perform()
    
    # Copy
    ActionChains(driver).key_down(Keys.CONTROL).send_keys("c").key_up(Keys.CONTROL).perform()
    
    # Click on password field and paste
    password = driver.find_element(By.ID, "password")
    password.click()
    
    ActionChains(driver).key_down(Keys.CONTROL).send_keys("v").key_up(Keys.CONTROL).perform()
    
    # Verify password field has the pasted text
    assert password.get_attribute("value") == "copy_me"
    
    driver.quit()