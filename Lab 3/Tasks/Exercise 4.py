import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

URL = "https://the-internet.herokuapp.com/checkboxes"


def check(step, actual, expected):
    """Print PASS/FAIL for one verification and return True/False."""
    ok = actual == expected
    print(f"{step:<28} actual={actual!s:<6} expected={expected!s:<6} {'PASS' if ok else 'FAIL'}")
    return ok


def main():
    driver = webdriver.Chrome()
    driver.maximize_window()
    wait = WebDriverWait(driver, 10)

    try:
        driver.get(URL)

        checkbox = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "#checkboxes input[type='checkbox']"))
        )

        initial = checkbox.is_selected()
        print(f"Initial state: {'checked' if initial else 'unchecked'}\n")

        results = []

        checkbox.click()
        results.append(check("After 1st click (flipped)", checkbox.is_selected(), not initial))

        checkbox.click()
        results.append(check("After 2nd click (original)", checkbox.is_selected(), initial))

        print("\nResult:", "ALL CHECKS PASSED" if all(results) else "SOME CHECKS FAILED")

        time.sleep(2)

    finally:
        driver.quit()

if __name__ == "__main__":
    main()