from selenium.webdriver.common.by import By

from BasePage.BasePage import BasePage


class login_page(BasePage):



    URL = "https://the-internet.herokuapp.com/login"

    username = (By.ID, "username")

    password = (By.ID, "password")

    LOGIN_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")


    def __init__(self,driver):
        super().__init__(driver) #if not written, python inherits automatically the parent's constructor


