import os
import time
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import (
    TimeoutException,
    NoSuchElementException,
    WebDriverException,
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(BASE_DIR, "screenshots")

SITES = {
    "demoqa": "https://demoqa.com",
    "wikipedia": "https://www.wikipedia.org",
    "python_org": "https://www.python.org",
}


def wait_for_full_load(driver, wait):
    wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
    wait.until(lambda d: d.execute_script("return document.readyState") == "complete")
    time.sleep(1)


def take_screenshot(driver, name):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = os.path.join(OUTPUT_DIR, f"{name}_{timestamp}.png")
    if driver.save_screenshot(path):
        return path
    return None


def google_logo_screenshot(driver, wait):
    driver.get("https://www.google.com")
    wait_for_full_load(driver, wait)

    locators = [
        (By.CSS_SELECTOR, "img.lnXdpd"),
        (By.CSS_SELECTOR, "img[alt='Google']"),
        (By.CSS_SELECTOR, "div.k1zIA img"),
        (By.CSS_SELECTOR, "svg[aria-label='Google']"),
    ]

    for locator in locators:
        try:
            logo = wait.until(EC.visibility_of_element_located(locator))
            path = os.path.join(
                OUTPUT_DIR, f"google_logo_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
            )
            if logo.screenshot(path):
                print(f"Saved element screenshot: {path}  (locator: {locator})")
                return
        except (TimeoutException, NoSuchElementException):
            continue
        except WebDriverException as e:
            print(f"Element screenshot failed] {e.msg}")
            continue

    print("[Warning] Google logo not found. Update the locator by inspecting the page HTML.")
    path = take_screenshot(driver, "google_fullpage_fallback")
    print(f"Saved fallback full-page screenshot: {path}")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    print(f"Saving screenshots to: {OUTPUT_DIR}\n")

    driver = webdriver.Chrome()
    driver.maximize_window()
    wait = WebDriverWait(driver, 15)

    try:
        for name, url in SITES.items():
            try:
                driver.get(url)
                wait_for_full_load(driver, wait)
                path = take_screenshot(driver, name)
                print(f"Saved: {path}  ({driver.title})")
            except TimeoutException:
                print(f"[Timeout] {name}: page did not load in time.")
            except WebDriverException as e:
                print(f"[Error] {name}: {e.msg}")

        try:
            google_logo_screenshot(driver, wait)
        except TimeoutException:
            print("[Timeout] Google page did not load in time.")
        except WebDriverException as e:
            print(f"[Error] Google: {e.msg}")

    finally:
        driver.quit()


if __name__ == "__main__":
    main()