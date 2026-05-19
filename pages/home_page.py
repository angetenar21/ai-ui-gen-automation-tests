from pages.base_page import BasePage
from selenium.webdriver.common.by import By

class HomePage(BasePage):
    # Locators
    CHAT_INPUT = (By.CSS_SELECTOR, "textarea")
    SEND_BUTTON = (By.XPATH, "//textarea/following-sibling::button[2]")
    STOP_BUTTON = (By.XPATH, "//button[contains(., 'Stop')]")
    PROFILE_BUTTON = (By.CSS_SELECTOR, "button[aria-label='User Profile']")
    
    def __init__(self, driver):
        super().__init__(driver)

    def load(self, url):
        self.navigate_to(url)
        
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
        # We wait for the 'Stop' button to disappear, meaning generation is done
        # AI generation can take longer, so we use a 60-second timeout
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        long_wait = WebDriverWait(self.driver, 60)
        long_wait.until(EC.invisibility_of_element_located(self.STOP_BUTTON))
        
    def is_profile_visible(self):
        # Useful to verify we are actually on the dashboard
        element = self.find(self.PROFILE_BUTTON)
        return element.is_displayed()
        
    def is_component_rendered(self):
        # Checks if the assistant generated a response bubble
        elements = self.driver.find_elements(By.XPATH, "//div[contains(@class, 'justify-start')]")
        return len(elements) > 0
