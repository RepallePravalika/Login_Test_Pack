from src.pages.login_page import LoginPage
from src.config.config import VALID_USERNAME, VALID_PASSWORD

def test_logout(driver):
    page = LoginPage(driver)
    page.open()
    page.login(VALID_USERNAME, VALID_PASSWORD)
    page.logout()

    assert "Login" in driver.title