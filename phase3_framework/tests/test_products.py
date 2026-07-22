import pytest
import allure
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage


@allure.feature("Products")
class TestProducts:
    
    @allure.title("Sort products by price low to high")
    @pytest.mark.regression
    def test_sort_by_price_low_high(self, driver):
        dashboard = LoginPage(driver).open().login("standard_user", "secret_sauce")
        assert dashboard.is_loaded()
        
        dashboard.sort_products("lohi")
        
        # Verify we're still on products page
        assert dashboard.is_loaded()

    @allure.title("Sort products by price high to low")
    @pytest.mark.regression
    def test_sort_by_price_high_low(self, driver):
        dashboard = LoginPage(driver).open().login("standard_user", "secret_sauce")
        assert dashboard.is_loaded()
        
        dashboard.sort_products("hilo")
        
        assert dashboard.is_loaded()

    @allure.title("Sort products by name Z to A")
    @pytest.mark.regression
    def test_sort_by_name_z_a(self, driver):
        dashboard = LoginPage(driver).open().login("standard_user", "secret_sauce")
        assert dashboard.is_loaded()
        
        dashboard.sort_products("za")
        
        assert dashboard.is_loaded()