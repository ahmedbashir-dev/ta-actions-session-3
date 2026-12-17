from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.user_feed_page import UserFeedPage


class LoginPage(BasePage):
    URL = "https://findmate.masterschool.com/auth"

    # Locators
    EMAIL = (By.ID, "form4")
    PASSWORD = (By.ID, "form5")
    LOGIN_BTN = (By.XPATH, "//button[@role='button' and text() = 'Login']")
    ERROR_MSG = (By.XPATH, "//p[@class='text-danger']")

    def load(self):
        self.open(self.URL)
        return self

    def is_error_displayed(self):
        return self.is_visible(self.ERROR_MSG)

    def login(self, email, password):
        self.type(self.EMAIL, email)
        self.type(self.PASSWORD, password)
        self.click(self.LOGIN_BTN)
        if self.is_error_displayed():
            return self
        return UserFeedPage(self.driver)
