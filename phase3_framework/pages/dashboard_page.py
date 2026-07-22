from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class DashboardPage(BasePage):
    PAGE_TITLE = (By.CLASS_NAME, "title")
    MENU_BTN = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    
    # Products
    PRODUCT_1_ADD = (By.ID, "add-to-cart-sauce-labs-backpack")
    PRODUCT_2_ADD = (By.ID, "add-to-cart-sauce-labs-bike-light")
    PRODUCT_1_REMOVE = (By.ID, "remove-sauce-labs-backpack")
    
    # Sort dropdown
    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")

    def is_loaded(self):
        return self.is_displayed(self.PAGE_TITLE)

    def get_page_title(self):
        return self.get_text(self.PAGE_TITLE)

    def add_product_to_cart(self, product_locator):
        # Wait for element to be clickable, then click
        element = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(product_locator)
        )
        element.click()
        
        # Wait for cart to update by checking badge appears or changes
        WebDriverWait(self.driver, 5).until(
            lambda d: len(d.find_elements(*self.CART_BADGE)) > 0 or 
                      d.find_element(*product_locator).get_attribute("id").startswith("remove")
        )
        return self

    def get_cart_count(self):
        badges = self.driver.find_elements(*self.CART_BADGE)
        if badges:
            try:
                return int(badges[0].text)
            except ValueError:
                return 0
        return 0

    def go_to_cart(self):
        self.click(self.CART_LINK)
        return self

    def logout(self):
        self.click(self.MENU_BTN)
        # Wait for menu to open and logout to be visible
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.LOGOUT_LINK)
        )
        self.click(self.LOGOUT_LINK)
        # Wait for navigation to complete
        WebDriverWait(self.driver, 10).until(
            EC.url_contains("saucedemo.com")
        )
        return self

    def sort_products(self, sort_value):
        from selenium.webdriver.support.ui import Select
        dropdown = self.driver.find_element(*self.SORT_DROPDOWN)
        Select(dropdown).select_by_value(sort_value)
        return self