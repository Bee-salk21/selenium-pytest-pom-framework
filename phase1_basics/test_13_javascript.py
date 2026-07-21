from selenium import webdriver
from selenium.webdriver.common.by import By


def test_scroll_to_element():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/infinite_scroll")
    
    # Find an element far down the page
    paragraphs = driver.find_elements(By.CLASS_NAME, "jscroll-added")
    
    # Scroll to the last paragraph using JavaScript
    last_para = paragraphs[-1]
    driver.execute_script("arguments[0].scrollIntoView();", last_para)
    
    # Verify we can see it
    assert last_para.is_displayed()
    
    driver.quit()


def test_click_hidden_element():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/dynamic_loading/1")
    
    # The "Hello World!" element is hidden initially with display: none
    hidden_element = driver.find_element(By.ID, "finish")
    
    # Check if visible using is_displayed() (Selenium's proper method)
    assert hidden_element.is_displayed() is False  # Hidden initially
    
    # Click start button
    driver.find_element(By.XPATH, "//button[text()='Start']").click()
    
    # Wait for element to become visible using explicit wait
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC
    
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.ID, "finish"))
    )
    
    # Now check if visible
    assert hidden_element.is_displayed() is True
    
    driver.quit()


def test_get_page_info_with_js():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/")
    
    # Get page title using JavaScript
    title = driver.execute_script("return document.title;")
    assert "The Internet" in title
    
    # Get current URL using JavaScript
    url = driver.execute_script("return document.URL;")
    assert "the-internet.herokuapp.com" in url
    
    # Get domain
    domain = driver.execute_script("return document.domain;")
    assert "the-internet.herokuapp.com" in domain
    
    driver.quit()


def test_set_value_with_js():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/login")
    
    username = driver.find_element(By.ID, "username")
    
    # Set value using JavaScript instead of send_keys
    driver.execute_script("arguments[0].value = 'js_user';", username)
    
    # Verify value was set
    assert username.get_attribute("value") == "js_user"
    
    driver.quit()