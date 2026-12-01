from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import (
    TimeoutException,
    NoSuchElementException,
    ElementNotInteractableException,
    ElementClickInterceptedException,
)

URL = "https://demoqa.com/dynamic-properties"


def safe_click(driver, element):
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
    try:
        element.click()
    except ElementClickInterceptedException:
        driver.execute_script("arguments[0].click();", element)


def click_when(driver, wait, locator, condition, label):
    """Wait for the given condition, then click. Handles the common errors."""
    try:
        element = wait.until(condition(locator))
        safe_click(driver, element)
        print(f"Clicked: {label}")
    except TimeoutException:
        print(f"[Timeout] {label}: condition not met. Check the locator {locator} and page state.")
    except NoSuchElementException:
        print(f"[NoSuchElement] {label}: locator {locator} not found. Is the correct page open?")
    except ElementNotInteractableException:
        print(f"[NotInteractable] {label}: element not ready. Wait for visibility or clickability.")


def main():
    driver = webdriver.Chrome()
    driver.maximize_window()
    wait = WebDriverWait(driver, 15)

    try:
        driver.get(URL)

        wait.until(EC.url_contains("dynamic-properties"))

        click_when(driver, wait, (By.ID, "enableAfter"),
                   EC.element_to_be_clickable, "Will enable 5 seconds button")

        try:
            btn = wait.until(EC.presence_of_element_located((By.ID, "colorChange")))
            wait.until(lambda d: "text-danger" in btn.get_attribute("class"))
            safe_click(driver, btn)
            print("Clicked: Color Change button")
        except TimeoutException:
            print("[Timeout] Color Change button never turned red.")
        except NoSuchElementException:
            print("[NoSuchElement] Color Change button not found.")

        click_when(driver, wait, (By.ID, "visibleAfter"),
                   EC.visibility_of_element_located, "Visible After 5 Seconds button")

    finally:
        input("Press Enter to close the browser...")
        driver.quit()


if __name__ == "__main__":
    main()