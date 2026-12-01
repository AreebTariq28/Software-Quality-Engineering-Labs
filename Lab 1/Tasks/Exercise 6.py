from selenium import webdriver
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://www.python.org")
time.sleep(2)
print(f"Site 1 -> Title: {driver.title} | URL: {driver.current_url}")

driver.get("https://www.wikipedia.org")
time.sleep(2)
print(f"Site 2 -> Title: {driver.title} | URL: {driver.current_url}")

driver.back()
time.sleep(2)
print(f"After Back -> Title: {driver.title}")

driver.forward()
time.sleep(2)
print(f"After Forward -> Title: {driver.title}")

driver.refresh()
time.sleep(2)
print(f"After Refresh -> Title: {driver.title}")

driver.quit()