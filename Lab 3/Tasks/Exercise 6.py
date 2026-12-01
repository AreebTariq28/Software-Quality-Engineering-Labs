import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait

URL = "https://the-internet.herokuapp.com/dropdown"


def show_selected(dropdown, action):
    """Print what is currently selected after an action."""
    option = dropdown.first_selected_option
    print(f"{action:<28} -> text: {option.text!r:<12} value: {option.get_attribute('value')!r}")


def main():
    driver = webdriver.Chrome()
    driver.maximize_window()
    wait = WebDriverWait(driver, 10)

    try:
        driver.get(URL)

        select_element = wait.until(EC.presence_of_element_located((By.ID, "dropdown")))
        dropdown = Select(select_element)

        print("Available options:", [o.text for o in dropdown.options], "\n")
        show_selected(dropdown, "Initial state")

        dropdown.select_by_visible_text("Option 1")
        show_selected(dropdown, "select_by_visible_text")
        time.sleep(1)

        dropdown.select_by_index(2)
        show_selected(dropdown, "select_by_index(2)")
        time.sleep(1)

        dropdown.select_by_value("1")
        show_selected(dropdown, "select_by_value('1')")

        time.sleep(2)

    finally:
        driver.quit()

if __name__ == "__main__":
    main()