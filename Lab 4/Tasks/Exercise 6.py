from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URL = "https://demoqa.com/alerts"

driver = webdriver.Chrome()
driver.maximize_window()
wait = WebDriverWait(driver, 10)

results = {}

def run_confirm(action):
    """Click the confirm button, handle the dialog, and return the result text."""
    btn = wait.until(EC.presence_of_element_located((By.ID, "confirmButton")))
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", btn)
    driver.execute_script("arguments[0].click();", btn)

    alert = wait.until(EC.alert_is_present())
    print(f"Dialog message: {alert.text}")

    if action == "accept":
        alert.accept()
    else:
        alert.dismiss()

    result = wait.until(EC.visibility_of_element_located((By.ID, "confirmResult")))
    return result.text

try:
    driver.get(URL)

    driver.execute_script(
        "document.querySelectorAll('#fixedban, footer').forEach(e => e.remove());"
    )

    results["accept"] = run_confirm("accept")
    print("After accept :", results["accept"])

    results["dismiss"] = run_confirm("dismiss")
    print("After dismiss:", results["dismiss"])

    print("\n--- Comparison ---")
    print(f"{'Action':<10} | Page response")
    print("-" * 35)
    for action, text in results.items():
        print(f"{action:<10} | {text}")

    assert results["accept"] != results["dismiss"], "Responses should differ"
    print("\nPASS: accept and dismiss produce different responses.")

finally:
    driver.quit()