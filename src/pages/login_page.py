from selenium.webdriver.common.by import By
from src.utils.helpers import click, type_text, get_text
from src.config.config import BASE_URL

class LoginPage:

    USERNAME = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    LOGIN_BTN = (By.ID, "submit")
    ERROR_MSG = (By.ID, "error")
    SUCCESS_MSG = (By.TAG_NAME, "h1")
    LOGOUT_BTN = (By.LINK_TEXT, "Log out")

    def __init__(self, driver):
        self.driver = driver

    def open(self):
        self.driver.get(BASE_URL)

    def login(self, username, password):
        type_text(self.driver, self.USERNAME, username)
        type_text(self.driver, self.PASSWORD, password)
        click(self.driver, self.LOGIN_BTN)

    def get_error_message(self):
        return get_text(self.driver, self.ERROR_MSG)

    def get_success_message(self):
        return get_text(self.driver, self.SUCCESS_MSG)

    def logout(self):
        click(self.driver, self.LOGOUT_BTN)