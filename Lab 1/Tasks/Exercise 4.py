from selenium import webdriver
import time

driver = webdriver.Chrome()

pages = [
    "https://www.python.org",
    "https://www.wikipedia.org",
    "https://www.github.com",
]

for url in pages:
    driver.get(url)
    time.sleep(2)

driver.back()
time.sleep(2)
driver.back()
time.sleep(2)
print(f"Title after Back x2: {driver.title}")

driver.forward()
time.sleep(2)
print(f"Title after Forward x1: {driver.title}")

driver.quit()