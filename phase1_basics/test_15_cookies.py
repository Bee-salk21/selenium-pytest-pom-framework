from selenium import webdriver
from selenium.webdriver.common.by import By


def test_get_all_cookies():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/")
    
    # Get all cookies
    cookies = driver.get_cookies()
    
    # Should have at least some cookies
    assert isinstance(cookies, list)
    
    driver.quit()


def test_add_and_get_cookie():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/")
    
    # Add a custom cookie
    driver.add_cookie({"name": "test_cookie", "value": "test_value"})
    
    # Get the specific cookie
    cookie = driver.get_cookie("test_cookie")
    
    assert cookie is not None
    assert cookie["value"] == "test_value"
    
    driver.quit()


def test_delete_cookie():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/")
    
    # Add a cookie
    driver.add_cookie({"name": "temp_cookie", "value": "temp_value"})
    assert driver.get_cookie("temp_cookie") is not None
    
    # Delete the cookie
    driver.delete_cookie("temp_cookie")
    
    # Verify it's gone
    assert driver.get_cookie("temp_cookie") is None
    
    driver.quit()


def test_delete_all_cookies():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/")
    
    # Add multiple cookies
    driver.add_cookie({"name": "cookie1", "value": "value1"})
    driver.add_cookie({"name": "cookie2", "value": "value2"})
    
    # Verify cookies exist
    assert len(driver.get_cookies()) >= 2
    
    # Delete all cookies
    driver.delete_all_cookies()
    
    # Verify all cookies are gone
    cookies = driver.get_cookies()
    assert len(cookies) == 0
    
    driver.quit()