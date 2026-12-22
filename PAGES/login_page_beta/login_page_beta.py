from selenium.webdriver.common.by import By




class login_page_beta():

    URL = "https://the-internet.herokuapp.com/login"

    username = (By.ID, "username")

    password = (By.ID, "password")

    LOGIN_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")


    def __init__(self,driver):
        self.driver = driver
        self.url =" https://the-internet.herokuapp.com/login"

    def open(self,driver):
        self.driver.get(self.URL)


    def enter_username(self,username):

        self.driver.find_element(*self.username).send_keys(username)


    def enter_password(self,password):

        self.driver.find_element(*self.password).send_keys(password)

    def click_login(self):

        self.driver.find_element(*self.LOGIN_BUTTON).click()