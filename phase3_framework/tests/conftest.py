import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
import allure


@pytest.fixture(scope="function")
def driver(request):
    chrome_options = Options()
    
    # THE CRITICAL PREFERENCE - disables "Change your password" popup
    chrome_options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,  # <-- THIS IS THE KEY!
        "autofill.profile_enabled": False,
        "autofill.credit_card_enabled": False
    })
    
    # Also exclude automation banner
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option('useAutomationExtension', False)
    
    driver = webdriver.Chrome(
        service=ChromeService(ChromeDriverManager().install()),
        options=chrome_options
    )
    driver.maximize_window()
    
    yield driver
    
    if request.node.rep_call.failed:
        screenshot = driver.get_screenshot_as_png()
        allure.attach(screenshot, name="Failure Screenshot", attachment_type=allure.attachment_type.PNG)
    
    driver.quit()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)