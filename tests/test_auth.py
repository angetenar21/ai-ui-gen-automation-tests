import pytest
import os
from dotenv import load_dotenv
from pages.auth_page import AuthPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Load variables from .env
load_dotenv()

class TestAuth:
    
    # 3. DATA-DRIVEN TESTING: Run this same test automatically with different bad data!
    @pytest.mark.parametrize("bad_email, bad_password", [
        ("fakeuser123@example.com", "wrongpassword123"), # Totally fake
        ("pokemon@poki.com", "wrongpassword123")         # Real email, wrong pass
    ])
    def test_invalid_login_shows_error(self, browser, base_url, bad_email, bad_password):
        """
        Verify that submitting incorrect credentials displays validation error.
        """
        auth_page = AuthPage(browser)
        auth_page.load(base_url)
        
        # Test with the injected parameters
        print(f"\\nTesting invalid login: {bad_email}")
        auth_page.login(bad_email, bad_password)
        
        error_text = auth_page.get_error_message()
        assert error_text != "", "Error message should be displayed"
        
    def test_successful_login_redirects(self, browser, base_url):
        auth_page = AuthPage(browser)
        auth_page.load(base_url)
        
        # Retrieve credentials securely from the .env file!
        real_email = os.getenv("TEST_EMAIL")
        real_password = os.getenv("TEST_PASSWORD")
        
        auth_page.login(real_email, real_password)
        
        WebDriverWait(browser, 10).until(
            EC.url_changes(f"{base_url}/auth")
        )
        
        assert "/auth" not in browser.current_url
