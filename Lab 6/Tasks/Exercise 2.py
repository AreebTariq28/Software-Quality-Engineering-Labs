import os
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

URL = "https://www.python.org"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
OUTPUT_DIR = os.path.join(BASE_DIR, "screenshots")

HEADER_LOCATORS = [
    (By.CSS_SELECTOR, "header"),
    (By.CSS_SELECTOR, "#header"),
    (By.CSS_SELECTOR, ".header"),
    (By.CSS_SELECTOR, "[role='banner']"),
    (By.CSS_SELECTOR, "nav"),
]


def wait_for_full_load(driver, wait):
    wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
    wait.until(lambda d: d.execute_script("return document.readyState") == "complete")


def capture_header(driver, wait):
    for locator in HEADER_LOCATORS:
        try:
            header = wait.until(EC.visibility_of_element_located(locator))
            driver.execute_script("arguments[0].scrollIntoView({block: 'start'});", header)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            path = os.path.join(OUTPUT_DIR, f"header_{timestamp}.png")
            if header.screenshot(path):
                print(f"Saved header screenshot: {path}  (locator: {locator})")
                return path
        except (TimeoutException, NoSuchElementException):
            continue
        except WebDriverException as e:
            print(f"Element screenshot failed] {e.msg}")
            continue

    print("[Warning] No header found. Inspect the page and add its locator to HEADER_LOCATORS.")
    return None

def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    driver = webdriver.Chrome()
    driver.maximize_window()
    wait = WebDriverWait(driver, 10)

    try:
        driver.get(URL)
        wait_for_full_load(driver, wait)
        capture_header(driver, wait)
    except TimeoutException:
        print("[Timeout] Page did not load in time.")
    except WebDriverException as e:
        print(f"[Error] {e.msg}")
    finally:
        driver.quit()

if __name__ == "__main__":
    main()