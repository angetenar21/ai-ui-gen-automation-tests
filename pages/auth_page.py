from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class AuthPage(BasePage):
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[type='email']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[type='password']")
    SUBMIT_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    ERROR_MESSAGE = (By.CSS_SELECTOR, ".bg-red-50")
    SUCCESS_MESSAGE = (By.CSS_SELECTOR, ".bg-emerald-50")
    TOGGLE_SIGN_UP = (By.XPATH, "//button[contains(text(), 'Create one now')]")
    
    def __init__(self, driver):
        super().__init__(driver)

    def load(self, url):
        super().load(url)

    def login(self, email, password):
        self.type_text(self.EMAIL_INPUT, email)
        self.type_text(self.PASSWORD_INPUT, password)
        self.click(self.SUBMIT_BUTTON)
        
    def register(self, email, password):
        self.click(self.TOGGLE_SIGN_UP)
        self.type_text(self.EMAIL_INPUT, email)
        self.type_text(self.PASSWORD_INPUT, password)
        self.click(self.SUBMIT_BUTTON)
        
    def get_error_message(self):
        error_element = self.find(self.ERROR_MESSAGE)
        return error_element.text
        
    def get_success_message(self):
        success_element = self.find(self.SUCCESS_MESSAGE)
        return success_element.text
