from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URL = "https://demoqa.com/alerts"
NAME = "Areeb"

driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 10)
try:
    driver.get(URL)
    driver.execute_script(
        "document.querySelectorAll('#fixedban, footer').forEach(e => e.remove());"
    )

    btn = wait.until(EC.presence_of_element_located((By.ID, "promtButton")))
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", btn)
    driver.execute_script("arguments[0].click();", btn)

    alert = wait.until(EC.alert_is_present())
    print("Prompt message:", alert.text)
    alert.send_keys(NAME)
    alert.accept()

    result = wait.until(EC.visibility_of_element_located((By.ID, "promptResult")))
    print("Result:", result.text)

    assert NAME in result.text, f"Expected '{NAME}' in result, got: '{result.text}'"
    print("PASS: result text contains the entered name.")

finally:
    driver.quit()