from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/tables")
driver.implicitly_wait(5)

xpath = "//table[@id='table1']/tbody/tr[3]/td[2]"

cell = driver.find_element(By.XPATH, xpath)

print("Cell text:", cell.text)

driver.quit()