from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_switch_to_new_window():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/windows")
    
    # Get original window handle
    original_window = driver.current_window_handle
    assert len(driver.window_handles) == 1  # Only one window open
    
    # Click link that opens new window
    driver.find_element(By.LINK_TEXT, "Click Here").click()
    
    # Wait for new window to open
    WebDriverWait(driver, 10).until(
        EC.number_of_windows_to_be(2)
    )
    
    # Get all window handles
    all_windows = driver.window_handles
    
    # Find the new window (the one that's not original)
    new_window = [w for w in all_windows if w != original_window][0]
    
    # Switch to new window
    driver.switch_to.window(new_window)
    
    # Verify we're on the new window
    assert "New Window" in driver.title
    assert driver.find_element(By.TAG_NAME, "h3").text == "New Window"
    
    # Close new window and switch back
    driver.close()
    driver.switch_to.window(original_window)
    
    # Verify we're back on original window by checking handle
    assert driver.current_window_handle == original_window
    
    driver.quit()


def test_open_link_in_new_tab():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/windows")
    
    original_window = driver.current_window_handle
    
    # Open link in new tab using Ctrl+Click
    from selenium.webdriver.common.keys import Keys
    from selenium.webdriver.common.action_chains import ActionChains
    
    link = driver.find_element(By.LINK_TEXT, "Click Here")
    ActionChains(driver).key_down(Keys.CONTROL).click(link).key_up(Keys.CONTROL).perform()
    
    # Wait for new tab
    WebDriverWait(driver, 10).until(
        EC.number_of_windows_to_be(2)
    )
    
    # Switch to new tab
    new_window = [w for w in driver.window_handles if w != original_window][0]
    driver.switch_to.window(new_window)
    
    assert "New Window" in driver.title
    
    # Switch back and close new tab
    driver.close()
    driver.switch_to.window(original_window)
    
    driver.quit()