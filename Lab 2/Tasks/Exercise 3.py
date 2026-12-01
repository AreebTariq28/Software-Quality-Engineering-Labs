from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.wikipedia.org")

links = driver.find_elements(By.TAG_NAME, "a")

print("Total links found:", len(links))

driver.quit()