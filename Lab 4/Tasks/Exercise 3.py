from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URL = "https://demoqa.com/alerts"

driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 10)


def click(element_id):
    """Scroll to a button and click it with JS (avoids ad overlays blocking clicks)."""
    btn = wait.until(EC.presence_of_element_located((By.ID, element_id)))
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", btn)
    driver.execute_script("arguments[0].click();", btn)


try:
    driver.get(URL)

    driver.execute_script(
        "document.querySelectorAll('#fixedban, footer').forEach(e => e.remove());"
    )

    click("alertButton")
    alert = wait.until(EC.alert_is_present())
    print("Simple alert message:", alert.text)
    alert.accept()

    click("confirmButton")
    alert = wait.until(EC.alert_is_present())
    print("Confirm dialog message:", alert.text)
    alert.accept()
    result = driver.find_element(By.ID, "confirmResult").text
    print("Confirm result:", result)

    click("promtButton")
    alert = wait.until(EC.alert_is_present())
    print("Prompt dialog message:", alert.text)
    alert.send_keys("Areeb")
    alert.accept()
    result = driver.find_element(By.ID, "promptResult").text
    print("Prompt result:", result)

finally:
    driver.quit()