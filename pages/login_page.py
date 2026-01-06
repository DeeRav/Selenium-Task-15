from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:

    USERNAME = (By.NAME, "username")
    PASSWORD = (By.NAME, "password")
    LOGIN_BTN = (By.XPATH, "//button[@type='submit']")
    DASHBOARD = (By.XPATH, "//h6[text()='Dashboard']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def login(self, username, password):
        self.wait.until(EC.visibility_of_element_located(self.USERNAME)).clear()
        self.wait.until(EC.visibility_of_element_located(self.USERNAME)).send_keys(username)

        self.wait.until(EC.visibility_of_element_located(self.PASSWORD)).clear()
        self.wait.until(EC.visibility_of_element_located(self.PASSWORD)).send_keys(password)

        self.wait.until(EC.element_to_be_clickable(self.LOGIN_BTN)).click()

    def is_login_successful(self):
        try:
            self.wait.until(EC.visibility_of_element_located(self.DASHBOARD))
            return True
        except:
            return False
