import os
import re
import pytest
from datetime import datetime
from selenium import webdriver

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SCREENSHOT_DIR = os.path.join(BASE_DIR, "failure_screenshots")


@pytest.fixture
def driver():
    drv = webdriver.Chrome()
    drv.maximize_window()
    yield drv
    drv.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when in ("setup", "call") and report.failed:
        drv = item.funcargs.get("driver")
        if drv is None:
            return

        os.makedirs(SCREENSHOT_DIR, exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        test_name = re.sub(r"[^\w\-]", "_", item.name)
        path = os.path.join(SCREENSHOT_DIR, f"{test_name}_{timestamp}.png")

        try:
            drv.save_screenshot(path)
            print(f"\nFailure screenshot saved: {path}")
        except Exception as e:
            print(f"\nCould not save screenshot: {e}")