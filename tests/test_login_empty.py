from src.pages.login_page import LoginPage

def test_login_empty_fields(driver):
    page = LoginPage(driver)
    page.open()
    page.login("", "")

    assert "Your username is invalid!" in page.get_error_message()