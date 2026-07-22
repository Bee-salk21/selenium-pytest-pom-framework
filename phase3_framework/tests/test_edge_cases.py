import pytest
import allure
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from pages.login_page import LoginPage


@allure.feature("Edge Cases")
class TestEdgeCases:
    
    @allure.title("Locked out user cannot login")
    @pytest.mark.regression
    def test_locked_out_user(self, driver):
        login_page = LoginPage(driver).open()
        login_page.login("locked_out_user", "secret_sauce")
        
        error = login_page.get_error_message()
        assert "locked out" in error.lower()

    @allure.title("Empty username and password shows error")
    @pytest.mark.regression
    def test_empty_credentials(self, driver):
        login_page = LoginPage(driver).open()
        login_page.login("", "")
        
        error = login_page.get_error_message()
        assert "Username is required" in error