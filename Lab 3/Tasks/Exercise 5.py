import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

URL = "https://demoqa.com/automation-practice-form"


def get_options(driver):
    """Return a list of (value, input_element, label_element) for the gender group."""
    options = []
    for radio in driver.find_elements(By.CSS_SELECTOR, "input[name='gender']"):
        radio_id = radio.get_attribute("id")
        label = driver.find_element(By.CSS_SELECTOR, f"label[for='{radio_id}']")
        options.append((radio.get_attribute("value"), radio, label))
    return options


def select_option(driver, label):
    """Click the label (the real radio input is hidden by the page's CSS).
    Falls back to a JS click if an ad or banner blocks the normal click."""
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", label)
    try:
        label.click()
    except Exception:
        driver.execute_script("arguments[0].click();", label)


def selected_values(options):
    return [value for value, radio, _ in options if radio.is_selected()]


def main():
    driver = webdriver.Chrome()
    driver.maximize_window()
    wait = WebDriverWait(driver, 10)

    try:
        driver.get(URL)
        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[name='gender']")))

        options = get_options(driver)
        names = [value for value, _, _ in options]
        print(f"Options found: {names}")
        print(f"Initially selected: {selected_values(options) or 'none'}\n")

        first_value, first_radio, first_label = options[0]
        second_value, second_radio, second_label = options[1]

        select_option(driver, first_label)
        print(f"Selected '{first_value}' -> is_selected(): {first_radio.is_selected()}")
        print(f"Currently selected in group: {selected_values(options)}\n")
        ok1 = first_radio.is_selected() and selected_values(options) == [first_value]

        select_option(driver, second_label)
        print(f"Selected '{second_value}' -> is_selected(): {second_radio.is_selected()}")
        print(f"'{first_value}' still selected? {first_radio.is_selected()}")
        print(f"Currently selected in group: {selected_values(options)}\n")
        ok2 = (
            second_radio.is_selected()
            and not first_radio.is_selected()
            and selected_values(options) == [second_value]
        )

        print(f"Check 1 (first option selected alone):  {'PASS' if ok1 else 'FAIL'}")
        print(f"Check 2 (only second option selected):  {'PASS' if ok2 else 'FAIL'}")

        time.sleep(2)

    finally:
        driver.quit()

if __name__ == "__main__":
    main()