from selenium import webdriver
import time

driver = webdriver.Chrome()

sites = [
    "https://www.python.org",
    "https://www.wikipedia.org",
    "https://www.github.com",
]

for url in sites:
    driver.get(url)
    time.sleep(2)
    print(f"Title: {driver.title} | URL: {driver.current_url}")

driver.back()
time.sleep(2)
driver.back()
time.sleep(2)
print(f"\nAfter going back twice -> Title: {driver.title}")

driver.forward()
time.sleep(2)
print(f"After going forward once -> Title: {driver.title}")

driver.quit()