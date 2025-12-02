import pytest
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from datetime import datetime
import os

driver = None

@pytest.fixture(scope="function")
def setup_driver(request):
    global driver
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()
    request.cls.driver = driver
    yield driver
    driver.quit()

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    extras = getattr(report, "extras", [])
    if report.when == "call":
        now = datetime.now().strftime("%H-%M-%S")
        name = f"cap_{item.name}_{now}.png"
        driver.save_screenshot(name)
        extras.append(pytest_html.extras.image(name))
        report.extras = extras
import pytest_html