from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class BasePage:

    def __init__(self,driver):

        self.driver = driver
        self.wait = WebDriverWait(driver,10)


    def open_url(self,url):

        self.driver.get(url)


    def find_element(self,locator):

        return self.wait.until(EC.visibility_of_element_located(locator))


    def click_element(self,locator):

        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()



    def  type_text(self,locator,text):

         element = self.find_element(locator)
         element.clear()
         element.send_keys(text)


    def get_text(self,locator):

        element = self.find_element(locator)

        return element.text

