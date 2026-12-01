from selenium import webdriver
import time

driver = webdriver.Chrome()

driver.get("https://www.python.org")
time.sleep(2)

title_before = driver.title
print(f"Title before refresh: {title_before}")

driver.refresh()
time.sleep(2)

title_after = driver.title
print(f"Title after refresh: {title_after}")

if title_before == title_after:
    print("Result: Title remained the SAME after refresh.")
else:
    print("Result: Title CHANGED after refresh.")

driver.quit()