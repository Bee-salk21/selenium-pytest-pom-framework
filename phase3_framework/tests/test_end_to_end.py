import pytest
import allure
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@allure.feature("End-to-End Flow")
class TestEndToEnd:
    
    @allure.title("Complete purchase flow")
    @pytest.mark.smoke
    def test_complete_purchase(self, driver):
        # Login
        dashboard = LoginPage(driver).open().login("standard_user", "secret_sauce")
        assert dashboard.is_loaded()
        
        # Add first product
        dashboard.add_product_to_cart(DashboardPage.PRODUCT_1_ADD)
        count1 = dashboard.get_cart_count()
        assert count1 == 1, f"After first add, expected 1, got {count1}"
        
        # Add second product
        dashboard.add_product_to_cart(DashboardPage.PRODUCT_2_ADD)
        count2 = dashboard.get_cart_count()
        assert count2 == 2, f"After second add, expected 2, got {count2}"
        
        # Go to cart
        dashboard.go_to_cart()
        
        # Proceed to checkout
        cart = CartPage(driver)
        cart.proceed_to_checkout()
        
        # Wait for checkout page to load - check for first-name field instead of URL
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.ID, "first-name"))
        )
        
        # Fill info and complete
        checkout = CheckoutPage(driver)
        checkout.fill_shipping_info("John", "Doe", "12345")
        checkout.continue_checkout()
        
        # Wait for checkout overview page - check for finish button
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.ID, "finish"))
        )
        
        checkout.finish_order()
        
        # Verify success - check for confirmation header
        WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.CLASS_NAME, "complete-header"))
        )
        
        assert "Thank you for your order!" in checkout.get_confirmation_message()

    @allure.title("Add and remove from cart")
    @pytest.mark.regression
    def test_add_remove_cart(self, driver):
        dashboard = LoginPage(driver).open().login("standard_user", "secret_sauce")
        
        # Add product
        dashboard.add_product_to_cart(DashboardPage.PRODUCT_1_ADD)
        assert dashboard.get_cart_count() == 1
        
        # Go to cart
        dashboard.go_to_cart()
        
        # Remove product
        cart = CartPage(driver)
        cart.remove_first_item()
        
        # Verify cart is empty
        count = cart.get_cart_items_count()
        assert count == 0, f"Expected 0 items, got {count}"

    @allure.title("Logout functionality")
    @pytest.mark.regression
    def test_logout(self, driver):
        dashboard = LoginPage(driver).open().login("standard_user", "secret_sauce")
        assert dashboard.is_loaded()
        
        # Logout
        dashboard.logout()
        
        # Verify we're back on login page by checking login button exists
        login_page = LoginPage(driver)
        assert login_page.is_on_login_page()