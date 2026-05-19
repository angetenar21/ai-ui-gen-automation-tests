from pages.base_page import BasePage
from selenium.webdriver.common.by import By

class HomePage(BasePage):
    CHAT_INPUT = (By.CSS_SELECTOR, "textarea")
    SEND_BUTTON = (By.XPATH, "//textarea/following-sibling::button[2]")
    STOP_BUTTON = (By.XPATH, "//button[contains(., 'Stop')]")
    PROFILE_BUTTON = (By.CSS_SELECTOR, "button[aria-label='User Profile']")
    
    def __init__(self, driver):
        super().__init__(driver)

    def load(self, url):
        super().load(url)
        
    def get_page_title(self):
        return self.get_title()
        
    def enter_prompt(self, text):
        self.type_text(self.CHAT_INPUT, text)
        
    def submit_prompt(self):
        self.click(self.SEND_BUTTON)
        
    def click_quick_start_card(self, label):
        locator = (By.XPATH, f"//button[contains(@class, 'hero-card')][.//div[contains(text(), '{label}')]]")
        self.click(locator)
        
    def wait_for_generation_to_complete(self):
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        long_wait = WebDriverWait(self.driver, 60)
        long_wait.until(EC.invisibility_of_element_located(self.STOP_BUTTON))
        
    def is_profile_visible(self):
        element = self.find(self.PROFILE_BUTTON)
        return element.is_displayed()
        
    def is_component_rendered(self):
        elements = self.driver.find_elements(By.XPATH, "//div[contains(@class, 'justify-start')]")
        return len(elements) > 0

    def logout(self):
        import time
        self.click(self.PROFILE_BUTTON)
        time.sleep(0.3)
        
        self.click((By.XPATH, "//button[contains(., 'Sign Out')]"))
        time.sleep(0.3)
        
        self.click((By.XPATH, "//div[contains(@class, 'flex gap-3')]//button[contains(., 'Sign Out')]"))
