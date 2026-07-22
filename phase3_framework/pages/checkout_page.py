from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CheckoutPage(BasePage):
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE_BTN = (By.ID, "continue")
    FINISH_BTN = (By.ID, "finish")
    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")

    def fill_shipping_info(self, first, last, postal):
        self.send_keys(self.FIRST_NAME, first)
        self.send_keys(self.LAST_NAME, last)
        self.send_keys(self.POSTAL_CODE, postal)
        return self

    def continue_checkout(self):
        self.click(self.CONTINUE_BTN)
        return self

    def finish_order(self):
        self.click(self.FINISH_BTN)
        return self

    def get_confirmation_message(self):
        return self.get_text(self.COMPLETE_HEADER)