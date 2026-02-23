import os
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

SCREENSHOT_DIR = "reports/screenshots"

def create_screenshot_folder():
    if not os.path.exists(SCREENSHOT_DIR):
        os.makedirs(SCREENSHOT_DIR)

def take_screenshot(driver, name):
    create_screenshot_folder()
    file_path = f"{SCREENSHOT_DIR}/{name}_{int(time.time())}.png"
    driver.save_screenshot(file_path)

def wait_for_element(driver, locator, timeout=10):
    try:
        wait = WebDriverWait(driver, timeout)
        return wait.until(EC.visibility_of_element_located(locator))
    except Exception:
        take_screenshot(driver, "wait_error")
        raise

def click(driver, locator):
    try:
        element = wait_for_element(driver, locator)
        element.click()
    except Exception:
        take_screenshot(driver, "click_error")
        raise

def type_text(driver, locator, text):
    try:
        element = wait_for_element(driver, locator)
        element.clear()
        element.send_keys(text)
    except Exception:
        take_screenshot(driver, "type_error")
        raise

def get_text(driver, locator):
    try:
        element = wait_for_element(driver, locator)
        return element.text
    except Exception:
        take_screenshot(driver, "gettext_error")
        raise