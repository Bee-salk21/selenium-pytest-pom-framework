from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CartPage(BasePage):
    CART_ITEM = (By.CLASS_NAME, "cart_item")
    CHECKOUT_BTN = (By.ID, "checkout")
    CONTINUE_SHOPPING_BTN = (By.ID, "continue-shopping")
    
    # Remove button for backpack
    REMOVE_BACKPACK = (By.ID, "remove-sauce-labs-backpack")

    def get_cart_items_count(self):
        return len(self.driver.find_elements(*self.CART_ITEM))

    def remove_first_item(self):
        # Find any remove button and click it
        remove_buttons = self.driver.find_elements(By.CSS_SELECTOR, "[id^='remove-']")
        if remove_buttons:
            remove_buttons[0].click()
            import time
            time.sleep(0.5)
        return self

    def proceed_to_checkout(self):
        # Just click checkout - popup is prevented by Chrome options
        self.click(self.CHECKOUT_BTN)
        return self

    def continue_shopping(self):
        self.click(self.CONTINUE_SHOPPING_BTN)
        return self