from selenium.webdriver.common.by import By

from BasePage.BasePage import BasePage

'''
@pytest.mark.parametrize( "username,password",
[
pytest.param("invalid","SuperSecretPassword!",id="invalid username"),
pytest.param("invalid","WrongPassword",id="invalid password"),
pytest.param("tomsmith","SuperSecretPassword!",id="access granted"), #only this test is supposed to be passed
]
)
'''


def test_login_page(driver):



    my_child_login_page = BasePage(driver)

    my_child_login_page.open_url("https://the-internet.herokuapp.com/login")

    my_child_login_page.find_element((By.ID, "username"))

    my_child_login_page.type_text((By.ID, "username"), "tomsmith")











