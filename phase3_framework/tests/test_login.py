import pytest
import allure
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from pages.login_page import LoginPage


@allure.feature("Authentication")
@allure.story("Login Functionality")
class TestLogin:
    
    @allure.title("Valid login with standard user")
    @pytest.mark.smoke
    def test_valid_login(self, driver):
        login_page = LoginPage(driver).open()
        login_page.login("standard_user", "secret_sauce")
        
        assert "inventory.html" in driver.current_url

    @allure.title("Invalid login shows error")
    @pytest.mark.regression
    def test_invalid_login(self, driver):
        login_page = LoginPage(driver).open()
        login_page.login("standard_user", "wrong_password")
        
        error = login_page.get_error_message()
        assert "Username and password do not match" in error