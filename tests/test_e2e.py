import pytest
import time
import os
from dotenv import load_dotenv
from pages.auth_page import AuthPage
from pages.home_page import HomePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

load_dotenv()

class TestEndToEnd:
    
    def test_login_and_generate_ui(self, browser, base_url):
        auth_page = AuthPage(browser)
        home_page = HomePage(browser)
        
        auth_page.load(base_url)
        
        real_email = os.getenv("TEST_EMAIL")
        real_password = os.getenv("TEST_PASSWORD")
        
        auth_page.login(real_email, real_password)
        
        WebDriverWait(browser, 10).until(
            EC.url_changes(f"{base_url}/auth")
        )
        assert home_page.is_profile_visible(), "Dashboard profile button not found"
        
        home_page.click_quick_start_card("Form")
        time.sleep(0.5)
        home_page.submit_prompt()
        
        home_page.wait_for_generation_to_complete()
        
        assert home_page.is_component_rendered(), "The AI finished, but no UI component was rendered on screen!"
        
        home_page.logout()
        
        WebDriverWait(browser, 10).until(
            EC.url_contains("/auth")
        )
        assert "/auth" in browser.current_url
