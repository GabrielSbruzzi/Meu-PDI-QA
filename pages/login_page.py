from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    URL = "https://www.saucedemo.com/"
    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR = (By.CSS_SELECTOR, "[data-test='error']")
    PRODUCTS_TITLE = (By.CSS_SELECTOR, ".title")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self):
        self.driver.get(self.URL)
        self.wait.until(EC.visibility_of_element_located(self.USERNAME))
        return self

    def login(self, username: str, password: str):
        user = self.wait.until(EC.visibility_of_element_located(self.USERNAME))
        user.clear()
        user.send_keys(username)

        password_field = self.driver.find_element(*self.PASSWORD)
        password_field.clear()
        password_field.send_keys(password)

        self.driver.find_element(*self.LOGIN_BUTTON).click()

    def error_message(self) -> str:
        return self.wait.until(EC.visibility_of_element_located(self.ERROR)).text

    def products_title(self) -> str:
        return self.wait.until(EC.visibility_of_element_located(self.PRODUCTS_TITLE)).text
