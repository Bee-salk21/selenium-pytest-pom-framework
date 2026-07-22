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
        
        # Add products
        dashboard.add_product_to_cart(DashboardPage.PRODUCT_1_ADD)
        dashboard.add_product_to_cart(DashboardPage.PRODUCT_2_ADD)
        assert dashboard.get_cart_count() == 2
        
        # Go to cart (click cart icon)
        driver.find_element(*DashboardPage.CART_BADGE).click()
        
        # Proceed to checkout
        cart = CartPage(driver)
        cart.proceed_to_checkout()
        
        # Wait for checkout page to load
        WebDriverWait(driver, 10).until(
            EC.url_contains("checkout-step-one")
        )
        
        # Fill info and complete
        checkout = CheckoutPage(driver)
        checkout.fill_shipping_info("John", "Doe", "12345")
        checkout.continue_checkout()
        
        # Wait for checkout step two
        WebDriverWait(driver, 10).until(
            EC.url_contains("checkout-step-two")
        )
        
        checkout.finish_order()
        
        # Verify success
        assert "Thank you for your order!" in checkout.get_confirmation_message()

    @allure.title("Add and remove from cart")
    @pytest.mark.regression
    def test_add_remove_cart(self, driver):
        dashboard = LoginPage(driver).open().login("standard_user", "secret_sauce")
        
        # Add product
        dashboard.add_product_to_cart(DashboardPage.PRODUCT_1_ADD)
        assert dashboard.get_cart_count() == 1
        
        # Click cart badge to go to cart
        driver.find_element(*DashboardPage.CART_BADGE).click()
        
        # Remove product
        cart = CartPage(driver)
        cart.remove_first_item()
        
        # Verify cart is empty
        assert cart.get_cart_items_count() == 0

    @allure.title("Logout functionality")
    @pytest.mark.regression
    def test_logout(self, driver):
        dashboard = LoginPage(driver).open().login("standard_user", "secret_sauce")
        assert dashboard.is_loaded()
        
        dashboard.logout()
        
        # After logout, we should be back on login page
        # Wait for login page to load
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "login-button"))
        )
        
        login_page = LoginPage(driver)
        assert login_page.is_on_login_page()