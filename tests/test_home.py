from pages.home_page import HomePage

class TestHomePage:
    def test_site_loads_successfully(self, browser, base_url):
        # Initialize the HomePage object
        home_page = HomePage(browser)
        
        # Navigate to the base URL passed from command line
        home_page.load(base_url)
        
        # Verify the title
        title = home_page.get_page_title()
        
        # Note: You can change the expected title to match your application
        assert title != "", "Page title should not be empty"
        print(f"\\nSuccessfully loaded site: {base_url} with title: '{title}'")
