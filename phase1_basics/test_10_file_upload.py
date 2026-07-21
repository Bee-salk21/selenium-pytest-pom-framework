from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import os


def test_file_upload():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/upload")
    
    # Create a temporary test file
    test_file_path = os.path.join(os.getcwd(), "test_upload.txt")
    with open(test_file_path, "w") as f:
        f.write("This is a test file for upload.")
    
    # Find the file input and send the file path directly
    file_input = driver.find_element(By.ID, "file-upload")
    file_input.send_keys(test_file_path)
    
    # Click upload button
    upload_button = driver.find_element(By.ID, "file-submit")
    upload_button.click()
    
    # Wait for upload success message
    success_msg = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.TAG_NAME, "h3"))
    )
    
    assert "File Uploaded!" in success_msg.text
    
    # Verify uploaded file name is shown
    uploaded_file = driver.find_element(By.ID, "uploaded-files")
    assert "test_upload.txt" in uploaded_file.text
    
    driver.quit()
    
    # Clean up: delete the temporary file
    os.remove(test_file_path)


def test_file_upload_using_css_selector():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/upload")
    
    # Create a temporary test file
    test_file_path = os.path.join(os.getcwd(), "sample.pdf")
    with open(test_file_path, "w") as f:
        f.write("Fake PDF content for testing.")
    
    # Use CSS selector to find file input
    file_input = driver.find_element(By.CSS_SELECTOR, "input[type='file']")
    file_input.send_keys(test_file_path)
    
    driver.find_element(By.ID, "file-submit").click()
    
    success = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.TAG_NAME, "h3"))
    )
    
    assert "File Uploaded!" in success.text
    
    driver.quit()
    os.remove(test_file_path)