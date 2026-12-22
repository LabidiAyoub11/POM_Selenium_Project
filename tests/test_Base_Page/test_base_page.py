from selenium.webdriver.common.by import By

from PAGES.BasePage.BasePage import BasePage


def test_base_page(driver):

    MyBasePage = BasePage(driver)

    MyBasePage.open_url("https://the-internet.herokuapp.com/login")

    #MyBasePage.find_element((By.ID, "username"))
    MyBasePage.type_text((By.ID, "username"),"tomsmith")

    MyBasePage.click_element((By.XPATH, "//button[normalize-space()='Login']"))

    MyBasePage.get_text((By.ID, "password"))

    #SuperSecretPassword!