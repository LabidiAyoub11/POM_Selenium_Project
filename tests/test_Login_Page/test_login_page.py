import pytest
from selenium.webdriver.common.by import By

from Login_Page.LoginPage import LoginPage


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



    my_child_login_page = LoginPage(driver)

    my_child_login_page.open_url(url)

    #my_child_login_page.find_element((By.ID, "username"))

    my_child_login_page.type_text(username_locator,username)

    #my_child_login_page.find_element((By.ID, "password"))

    my_child_login_page.type_text(password_locator,password)






    my_child_login_page.click_element(
        (By.CSS_SELECTOR, "button[type='submit']")
    )


    assert "/secure" in driver.current_url















