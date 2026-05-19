import pytest
import os
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

# Required for pytest-html screenshot attachment
try:
    from pytest_html import extras
except ImportError:
    extras = None

# Ensure screenshots directory exists
os.makedirs("screenshots", exist_ok=True)

def pytest_addoption(parser):
    parser.addoption("--url", action="store", default="http://34.44.124.140", help="Base URL for the application under test")

@pytest.fixture(scope="session")
def base_url(request):
    return request.config.getoption("--url")

@pytest.fixture(scope="function")
def browser(request):
    chrome_options = Options()
    
    # 1. HEADLESS MODE: Run invisibly in the background for 10x speed
    chrome_options.add_argument("--headless=new")
    chrome_options.add_argument("--window-size=1920,1080")
    
    # Selenium 4.6+ auto-manages drivers
    driver = webdriver.Chrome(options=chrome_options)
    driver.implicitly_wait(10)
    
    # Attach driver to request so our screenshot hook can access it
    request.node.driver = driver
    
    yield driver
    
    driver.quit()

# 2. CAPTURE EVIDENCE: Pytest Hook to take screenshot on failure
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    
    # We only care about actual test failures (not setup/teardown failures)
    if rep.when == "call" and rep.failed:
        driver = getattr(item, "driver", None)
        if driver:
            # Create a safe filename based on the test name
            safe_name = item.name.replace("/", "_").replace(":", "_").replace("[", "_").replace("]", "_")
            screenshot_path = f"screenshots/{safe_name}.png"
            driver.save_screenshot(screenshot_path)
            
            # Attach the screenshot to the HTML report
            if extras:
                extra = getattr(rep, "extra", [])
                extra.append(extras.image(screenshot_path))
                rep.extra = extra
                
            # Attach the screenshot to the Allure report
            try:
                import allure
                allure.attach(
                    driver.get_screenshot_as_png(),
                    name=f"Screenshot: {safe_name}",
                    attachment_type=allure.attachment_type.PNG
                )
            except ImportError:
                pass
