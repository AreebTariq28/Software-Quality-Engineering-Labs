import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

URL = "https://demoqa.com/automation-practice-form"

FIRST_NAME = "Areeb"
LAST_NAME = "Tariq"
EMAIL = "areeb.tariq@example.com"
GENDER = "Male"
MOBILE = "03001234567"
MOBILE = "0300123456"

GENDER_IDS = {
    "Male": "gender-radio-1",
    "Female": "gender-radio-2",
    "Other": "gender-radio-3",
}

def scroll_and_click(driver, element):
    """Scroll to the element and click it. Falls back to a JS click
    if an ad or banner is blocking the normal click."""
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
    try:
        element.click()
    except Exception:
        driver.execute_script("arguments[0].click();", element)

def main():
    driver = webdriver.Chrome()
    driver.maximize_window()
    wait = WebDriverWait(driver, 10)

    try:
        driver.get(URL)

        first_name = wait.until(EC.visibility_of_element_located((By.ID, "firstName")))
        last_name = driver.find_element(By.ID, "lastName")
        email = driver.find_element(By.ID, "userEmail")

        first_name.send_keys(FIRST_NAME)
        last_name.send_keys(LAST_NAME)
        email.send_keys(EMAIL)

        radio_id = GENDER_IDS[GENDER]
        gender_label = driver.find_element(By.CSS_SELECTOR, f"label[for='{radio_id}']")
        scroll_and_click(driver, gender_label)

        mobile = driver.find_element(By.ID, "userNumber")
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", mobile)
        mobile.send_keys(MOBILE)

        checks = [
            ("First name", first_name.get_attribute("value"), FIRST_NAME),
            ("Last name", last_name.get_attribute("value"), LAST_NAME),
            ("Email", email.get_attribute("value"), EMAIL),
            ("Mobile", mobile.get_attribute("value"), MOBILE),
            (
                "Gender",
                GENDER if driver.find_element(By.ID, radio_id).is_selected() else "Not selected",
                GENDER,
            ),
        ]

        print("\n--- Verification ---")
        all_ok = True
        for label, actual, expected in checks:
            ok = actual == expected
            all_ok = all_ok and ok
            print(f"{label:<11}: {actual!r:<28} {'PASS' if ok else 'FAIL (expected ' + repr(expected) + ')'}")

        print("\nResult:", "ALL CHECKS PASSED" if all_ok else "SOME CHECKS FAILED")

        time.sleep(3)

    finally:
        driver.quit()

if __name__ == "__main__":
    main()