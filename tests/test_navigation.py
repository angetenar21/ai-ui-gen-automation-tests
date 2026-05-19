import pytest
import os
import time
from dotenv import load_dotenv
from pages.auth_page import AuthPage
from pages.home_page import HomePage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

load_dotenv()

class TestNavigation:
    
    @pytest.fixture(autouse=True)
    def setup_login(self, browser, base_url):
        """
        Runs before each test in this class.
        Logs the user in so they are on the dashboard with the sidebar visible.
        """
        auth_page = AuthPage(browser)
        auth_page.load(base_url)
        
        real_email = os.getenv("TEST_EMAIL")
        real_password = os.getenv("TEST_PASSWORD")
        auth_page.login(real_email, real_password)
        
        # Wait until we are successfully redirected away from /auth
        WebDriverWait(browser, 10).until(
            EC.url_changes(f"{base_url}/auth")
        )
    
    @pytest.mark.parametrize("page_name, expected_url_path", [
        ("Gallery", "/gallery"),
        ("Inspector", "/inspector"),
        ("History", "/history"),
        ("Tester", "/tester")
    ])
    def test_sidebar_navigation(self, browser, base_url, page_name, expected_url_path):
        """
        Test that clicking a link in the sidebar successfully routes 
        the application to the correct page URL without errors.
        """
        home_page = HomePage(browser)
        
        print(f"\\nTesting navigation to: {page_name}")
        
        # Click the sidebar link
        home_page.click_sidebar_link(page_name)
        
        # Wait for the URL to contain the expected path
        WebDriverWait(browser, 5).until(
            EC.url_contains(expected_url_path)
        )
        
        # Assert that the route actually changed
        assert expected_url_path in browser.current_url
        print(f"Successfully navigated to {browser.current_url}")
