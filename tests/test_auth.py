import pytest
import os
from dotenv import load_dotenv
from pages.auth_page import AuthPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

load_dotenv()

class TestAuth:
    
    @pytest.mark.parametrize("bad_email, bad_password", [
        ("fakeuser123@example.com", "wrongpassword123"),
        ("pokemon@poki.com", "wrongpassword123")
    ])
    def test_invalid_login_shows_error(self, browser, base_url, bad_email, bad_password):
        """Verify that submitting incorrect credentials displays validation error."""
        auth_page = AuthPage(browser)
        auth_page.load(base_url)
        
        auth_page.login(bad_email, bad_password)
        
        error_text = auth_page.get_error_message()
        assert error_text != "", "Error message should be displayed"
        
    def test_successful_login_redirects(self, browser, base_url):
        auth_page = AuthPage(browser)
        auth_page.load(base_url)
        
        real_email = os.getenv("TEST_EMAIL")
        real_password = os.getenv("TEST_PASSWORD")
        
        auth_page.login(real_email, real_password)
        
        WebDriverWait(browser, 10).until(
            EC.url_changes(f"{base_url}/auth")
        )
        
        assert "/auth" not in browser.current_url
