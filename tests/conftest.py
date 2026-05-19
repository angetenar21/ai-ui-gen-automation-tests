import pytest
import os
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

try:
    from pytest_html import extras
except ImportError:
    extras = None

os.makedirs("screenshots", exist_ok=True)

def pytest_addoption(parser):
    parser.addoption("--url", action="store", default="http://34.44.124.140", help="Base URL for the application under test")

@pytest.fixture(scope="session")
def base_url(request):
    return request.config.getoption("--url")

@pytest.fixture(scope="function")
def browser(request):
    chrome_options = Options()
    chrome_options.add_argument("--headless=new")
    chrome_options.add_argument("--window-size=1920,1080")
    
    driver = webdriver.Chrome(options=chrome_options)
    driver.implicitly_wait(10)
    
    request.node.driver = driver
    
    yield driver
    
    driver.quit()

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    
    if rep.when == "call" and rep.failed:
        driver = getattr(item, "driver", None)
        if driver:
            safe_name = item.name.replace("/", "_").replace(":", "_").replace("[", "_").replace("]", "_")
            screenshot_path = f"screenshots/{safe_name}.png"
            driver.save_screenshot(screenshot_path)
            
            if extras:
                extra = getattr(rep, "extra", [])
                extra.append(extras.image(screenshot_path))
                rep.extra = extra
                
            try:
                import allure
                allure.attach(
                    driver.get_screenshot_as_png(),
                    name=f"Screenshot: {safe_name}",
                    attachment_type=allure.attachment_type.PNG
                )
            except ImportError:
                pass
