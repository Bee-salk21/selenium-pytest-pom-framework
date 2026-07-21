from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time


def test_google_search():
    # 1. Open Chrome browser
    driver = webdriver.Chrome()
    
    # 2. Go to Google
    driver.get("https://www.google.com")
    
    # 3. Find the search box and type "hello world"
    search_box = driver.find_element(By.NAME, "q")
    search_box.send_keys("hello world")
    search_box.send_keys(Keys.RETURN)
    
    # 4. Wait a bit for results to load (we'll learn proper waits later!)
    time.sleep(2)
    
    # 5. Check that "hello" is somewhere on the page
    assert "hello" in driver.page_source.lower(), "Word 'hello' not found on page!"
    
    # 6. Close the browser
    driver.quit()