from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select


def test_select_by_visible_text():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/dropdown")
    
    # Find the dropdown element
    dropdown = driver.find_element(By.ID, "dropdown")
    
    # Create a Select object
    select = Select(dropdown)
    
    # Select by visible text
    select.select_by_visible_text("Option 1")
    
    # Verify selection
    selected = select.first_selected_option
    assert selected.text == "Option 1"
    
    driver.quit()


def test_select_by_value():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/dropdown")
    
    dropdown = driver.find_element(By.ID, "dropdown")
    select = Select(dropdown)
    
    # Select by value attribute
    select.select_by_value("2")
    
    selected = select.first_selected_option
    assert selected.text == "Option 2"
    
    driver.quit()


def test_select_by_index():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/dropdown")
    
    dropdown = driver.find_element(By.ID, "dropdown")
    select = Select(dropdown)
    
    # Select by index (0-based, so index 1 = Option 1)
    select.select_by_index(1)
    
    selected = select.first_selected_option
    assert selected.text == "Option 1"
    
    driver.quit()


def test_all_options_count():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/dropdown")
    
    dropdown = driver.find_element(By.ID, "dropdown")
    select = Select(dropdown)
    
    # Get all options
    all_options = select.options
    
    # Should have 3 options: "Please select an option", "Option 1", "Option 2"
    assert len(all_options) == 3
    
    # Verify option texts
    option_texts = [opt.text for opt in all_options]
    assert "Please select an option" in option_texts
    assert "Option 1" in option_texts
    assert "Option 2" in option_texts
    
    driver.quit()