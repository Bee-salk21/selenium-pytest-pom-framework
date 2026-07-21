from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_navigate_back_and_forward():
    driver = webdriver.Chrome()
    
    # Open page 1
    driver.get("https://the-internet.herokuapp.com/")
    home_url = driver.current_url
    home_title = driver.title
    
    # Click a link to go to another page
    link = driver.find_element(By.LINK_TEXT, "Form Authentication")
    link.click()
    
    # Wait for new page to load
    WebDriverWait(driver, 10).until(
        EC.url_contains("login")
    )
    
    login_url = driver.current_url
    login_title = driver.title
    
    # Go back to home page
    driver.back()
    WebDriverWait(driver, 10).until(
        EC.url_to_be(home_url)
    )
    
    assert driver.current_url == home_url
    
    # Go forward to login page again
    driver.forward()
    WebDriverWait(driver, 10).until(
        EC.url_to_be(login_url)
    )
    
    assert driver.current_url == login_url
    
    driver.quit()


def test_refresh_page():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/login")
    
    # Type something in username
    username = driver.find_element(By.ID, "username")
    username.send_keys("test_user")
    
    # Refresh the page
    driver.refresh()
    
    # Wait for page to reload
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "username"))
    )
    
    # After refresh, the text should be cleared
    username = driver.find_element(By.ID, "username")
    assert username.get_attribute("value") == ""
    
    driver.quit()


def test_get_page_info():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/")
    
    # Get page title
    title = driver.title
    assert "The Internet" in title
    
    # Get current URL
    url = driver.current_url
    assert "the-internet.herokuapp.com" in url
    
    # Get page source (HTML)
    page_source = driver.page_source
    assert "<html" in page_source
    
    driver.quit()