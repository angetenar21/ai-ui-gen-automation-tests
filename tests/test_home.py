from pages.home_page import HomePage

class TestHomePage:
    def test_site_loads_successfully(self, browser, base_url):
        home_page = HomePage(browser)
        home_page.load(base_url)
        
        title = home_page.get_page_title()
        
        assert title != "", "Page title should not be empty"
