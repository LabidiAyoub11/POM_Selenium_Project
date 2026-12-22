from selenium.webdriver.common.by import By

from PAGES.BasePage.BasePage import BasePage


class Secure_Page(BasePage):

    LOGOUT_BUTTON = (By.CSS_SELECTOR, "a[href='/logout']")
    FLASH_MESSAGE = (By.ID, "flash")

    def get_success_message(self):
        return self.get_text(self.FLASH_MESSAGE)

    def click_logout(self):

        self.click_element(self.LOGOUT_BUTTON)

        # Local import avoids circular imports
        from PAGES.Login_Page.LoginPage import LoginPage


        return LoginPage(self.driver)