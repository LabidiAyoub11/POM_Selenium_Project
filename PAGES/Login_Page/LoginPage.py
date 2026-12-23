from selenium.webdriver.common.by import By

from PAGES.BasePage.BasePage import BasePage
from PAGES.SECURE_Page.secure_page import Secure_Page


class LoginPage(BasePage):

    URL = "https://the-internet.herokuapp.com/login"

    username_locator = (By.ID, "username")
    password_locator = (By.ID, "password")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")

    FLASH_MESSAGE = (By.ID, "flash")

    def __init__(self, driver):
        super().__init__(driver)

    def open_login_page(self):
        self.open_url(self.URL)

    def enter_username(self, username):
        self.type_text(self.username_locator, username)

    def enter_password(self, password):
        self.type_text(self.password_locator, password)

    def login(self, username, password):

        self.enter_username(username)
        self.enter_password(password)

        self.click_element(self.LOGIN_BUTTON)

        return Secure_Page(self.driver)

    def get_logout_message(self):
        return self.get_text(self.FLASH_MESSAGE)

