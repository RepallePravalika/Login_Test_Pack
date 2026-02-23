from src.pages.login_page import LoginPage
from src.config.config import VALID_USERNAME, INVALID_PASSWORD,INVALID_USERNAME, VALID_PASSWORD

def test_login_invalid_password(driver):
    page = LoginPage(driver)
    page.open()
    page.login(VALID_USERNAME, INVALID_PASSWORD)

    assert "Your password is invalid!" in page.get_error_message()


def test_login_invalid_username(driver):
    page = LoginPage(driver)
    page.open()
    page.login(INVALID_USERNAME, VALID_PASSWORD)

    assert "Your username is invalid!" in page.get_error_message()