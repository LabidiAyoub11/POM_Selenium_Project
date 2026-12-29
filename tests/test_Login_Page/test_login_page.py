# Jenkins CI automatic build trigger test:

#import csv

import pytest
from selenium.webdriver.common.by import By
#from pathlib import Path
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from    PAGES.Login_Page.LoginPage import LoginPage

import logging

logger = logging.getLogger(__name__)


@pytest.mark.parametrize(
    "url,username_locator,username,password_locator,password",
    [
        pytest.param(
            "https://the-internet.herokuapp.com/login",
            (By.ID, "username"),
            "tomsmith",
            (By.ID, "password"),
            "SuperSecretPassword!",
            id="access_granted"
        )
    ]
)


def test_login_page(driver,url,username_locator,username,password_locator,password):

    wait = WebDriverWait(driver, 10)

    logger.info("Starting login test")

    my_child_login_page = LoginPage(driver)

    my_child_login_page.open_url(url)

    #my_child_login_page.find_element((By.ID, "username"))

    my_child_login_page.type_text(username_locator,username)

    #my_child_login_page.find_element((By.ID, "password"))

    my_child_login_page.type_text(password_locator,password)

    my_child_login_page.click_element(
        (By.CSS_SELECTOR, "button[type='submit']")
    )

    logger.info("Login Submitted")

    wait.until(EC.url_contains("/secure"))

    assert "/secure" in driver.current_url

    logger.info("Login Succeeded")

    logger.info("Login test passed")




#with open("TEST_DATA/test_data.json", "r", encoding="utf-8") as file:
    #test_data = json.load(file)




"""def load_login_data():

    project_root = Path(__file__).resolve().parent.parent

    file_path = project_root / "TEST_DATA" / "test_data.json"

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)
        
        """

"""
def test_load_login_csv():

    project_root = Path(__file__).resolve().parent.parent

    file_path = project_root / "TEST_DATA" / "login_data.csv"

    with open(file_path, "r", encoding="utf-8", newline="") as file:

        reader = csv.DictReader(file)

        test_data = list(reader)

    return test_data
    
"""

# this is a comment














