from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URL = "https://demoqa.com/alerts"

driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 10)

try:
    driver.get(URL)

    driver.execute_script(
        "document.querySelectorAll('#fixedban, footer').forEach(e => e.remove());"
    )

    btn = wait.until(EC.presence_of_element_located((By.ID, "confirmButton")))
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", btn)
    driver.execute_script("arguments[0].click();", btn)

    alert = wait.until(EC.alert_is_present())
    print("Dialog message:", alert.text)
    alert.dismiss()

    result = wait.until(EC.visibility_of_element_located((By.ID, "confirmResult")))
    print("Result:", result.text)

finally:
    driver.quit()