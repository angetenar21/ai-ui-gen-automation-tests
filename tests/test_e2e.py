import pytest
import time
import os
from dotenv import load_dotenv
from pages.auth_page import AuthPage
from pages.home_page import HomePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Load variables from .env
load_dotenv()

class TestEndToEnd:
    
    def test_login_and_generate_ui(self, browser, base_url):
        auth_page = AuthPage(browser)
        home_page = HomePage(browser)
        
        auth_page.load(base_url)
        
        # Pull from .env instead of hardcoding
        real_email = os.getenv("TEST_EMAIL")
        real_password = os.getenv("TEST_PASSWORD")
        
        print(f"\\n[1/4] Logging in with secure account from .env: {real_email}")
        auth_page.login(real_email, real_password)
        
        WebDriverWait(browser, 10).until(
            EC.url_changes(f"{base_url}/auth")
        )
        assert home_page.is_profile_visible(), "Dashboard profile button not found"
        
        home_page.click_quick_start_card("Form")
        time.sleep(0.5)
        home_page.submit_prompt()
        
        home_page.wait_for_generation_to_complete()
        
        # 4. HARD ASSERTIONS: Verify the AI actually rendered a component on screen!
        print("[5/5] Verifying the component was rendered to the DOM...")
        assert home_page.is_component_rendered(), "The AI finished, but no UI component was rendered on screen!"
        print("Success! Component visually verified.")
