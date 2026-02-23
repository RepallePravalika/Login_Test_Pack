from src.pages.login_page import LoginPage
from src.config.config import VALID_USERNAME, VALID_PASSWORD

def test_login_valid(driver):
    page = LoginPage(driver)
    page.open()
    page.login(VALID_USERNAME, VALID_PASSWORD)

    assert "Logged In Successfully" in page.get_success_message()