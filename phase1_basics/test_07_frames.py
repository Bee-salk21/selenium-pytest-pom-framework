from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_switch_to_frame_by_id():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/iframe")
    
    # Switch to frame by ID
    driver.switch_to.frame("mce_0_ifr")
    
    # Find the body inside the iframe
    body = driver.find_element(By.ID, "tinymce")
    
    # Use JavaScript to set text (clear + type in one go)
    driver.execute_script("arguments[0].innerHTML = 'Hello from inside the frame!';", body)
    
    # Verify text using JavaScript to get innerHTML
    text = driver.execute_script("return arguments[0].innerHTML;", body)
    assert "Hello from inside the frame!" in text
    
    # Switch back to main page
    driver.switch_to.default_content()
    
    # Verify we can access main page elements
    heading = driver.find_element(By.XPATH, "//h3")
    assert "An iFrame containing the TinyMCE WYSIWYG Editor" in heading.text
    
    driver.quit()

def test_switch_to_nested_frames():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/nested_frames")
    
    # Switch to top frame
    driver.switch_to.frame("frame-top")
    
    # Switch to middle frame inside top frame
    driver.switch_to.frame("frame-middle")
    
    # Find content in middle frame
    middle_text = driver.find_element(By.ID, "content")
    assert "MIDDLE" in middle_text.text
    
    # Go back to parent frame (top)
    driver.switch_to.parent_frame()
    
    # Switch to left frame inside top
    driver.switch_to.frame("frame-left")
    left_text = driver.find_element(By.TAG_NAME, "body")
    assert "LEFT" in left_text.text
    
    # Go back to main page
    driver.switch_to.default_content()
    
    # Switch to bottom frame directly
    driver.switch_to.frame("frame-bottom")
    bottom_text = driver.find_element(By.TAG_NAME, "body")
    assert "BOTTOM" in bottom_text.text
    
    driver.quit()