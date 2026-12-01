import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException

URL = "https://demoqa.com/dynamic-properties"

def new_driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get(URL)
    return driver

def time_implicit(locator, timeout=10):
    driver = new_driver()
    try:
        driver.implicitly_wait(timeout)
        start = time.perf_counter()
        driver.find_element(*locator)
        return time.perf_counter() - start
    except NoSuchElementException:
        return None
    finally:
        driver.quit()

def time_explicit(locator, condition, timeout=10):
    driver = new_driver()
    try:
        start = time.perf_counter()
        WebDriverWait(driver, timeout).until(condition(locator))
        return time.perf_counter() - start
    except TimeoutException:
        return None
    finally:
        driver.quit()

def fmt(seconds):
    return f"{seconds:.2f}s" if seconds is not None else "failed"

def main():

    visible = (By.ID, "visibleAfter")
    t_imp = time_implicit(visible)
    t_exp = time_explicit(visible, EC.visibility_of_element_located)

    enable = (By.ID, "enableAfter")
    t_imp2 = time_implicit(enable)
    t_exp2 = time_explicit(enable, EC.element_to_be_clickable)

    print("\n" + "=" * 62)
    print(f"{'Test':<36}{'Implicit':>12}{'Explicit':>12}")
    print("-" * 62)
    print(f"{'Visible After 5 Seconds button':<36}{fmt(t_imp):>12}{fmt(t_exp):>12}")
    print(f"{'Will Enable 5 Seconds button':<36}{fmt(t_imp2):>12}{fmt(t_exp2):>12}")
    print("=" * 62)
    print("\nNote: in test 2, implicit wait 'finds' the button instantly,")
    print("but it is still disabled. Explicit wait waits until it is clickable.")


if __name__ == "__main__":
    main()