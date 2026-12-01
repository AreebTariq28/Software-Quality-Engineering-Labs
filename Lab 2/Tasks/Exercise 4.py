from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/login")
driver.implicitly_wait(5)

field_by_id = driver.find_element(By.ID, "username")
print("Found username field using ID")

field_by_name = driver.find_element(By.NAME, "username")
print("Found username field using NAME")

field_by_css = driver.find_element(By.CSS_SELECTOR, "input#username")
print("Found username field using CSS_SELECTOR")

driver.quit()