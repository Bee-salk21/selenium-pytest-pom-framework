from selenium import webdriver
from selenium.webdriver.common.by import By


def test_checkbox_select_and_deselect():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/checkboxes")
    
    # Find all checkboxes
    checkboxes = driver.find_elements(By.CSS_SELECTOR, "input[type='checkbox']")
    assert len(checkboxes) == 2
    
    # Checkbox 1: initially unchecked
    cb1 = checkboxes[0]
    assert cb1.is_selected() is False
    
    # Select checkbox 1
    cb1.click()
    assert cb1.is_selected() is True
    
    # Deselect checkbox 1
    cb1.click()
    assert cb1.is_selected() is False
    
    # Checkbox 2: initially checked
    cb2 = checkboxes[1]
    assert cb2.is_selected() is True
    
    # Deselect checkbox 2
    cb2.click()
    assert cb2.is_selected() is False
    
    # Select checkbox 2 again
    cb2.click()
    assert cb2.is_selected() is True
    
    driver.quit()


def test_select_all_checkboxes():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/checkboxes")
    
    checkboxes = driver.find_elements(By.CSS_SELECTOR, "input[type='checkbox']")
    
    # Select all checkboxes
    for cb in checkboxes:
        if not cb.is_selected():
            cb.click()
    
    # Verify all are selected
    for cb in checkboxes:
        assert cb.is_selected() is True
    
    driver.quit()


def test_deselect_all_checkboxes():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/checkboxes")
    
    checkboxes = driver.find_elements(By.CSS_SELECTOR, "input[type='checkbox']")
    
    # Deselect all checkboxes
    for cb in checkboxes:
        if cb.is_selected():
            cb.click()
    
    # Verify all are deselected
    for cb in checkboxes:
        assert cb.is_selected() is False
    
    driver.quit()