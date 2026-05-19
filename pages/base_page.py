from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)

    def load(self, url):
        self.driver.get(url)
        
    def click_sidebar_link(self, link_name):
        from selenium.webdriver.common.by import By
        locator = (By.XPATH, f"//nav//a[.//span[contains(text(), '{link_name}')]]")
        self.click(locator)

    def find(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    def type_text(self, locator, text):
        element = self.find(locator)
        element.clear()
        element.send_keys(text)

    def get_title(self):
        return self.driver.title
