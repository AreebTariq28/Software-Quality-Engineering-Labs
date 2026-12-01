from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.selenium.dev/selenium/web/web-form.html")
driver.implicitly_wait(5)

text_inputs = driver.find_elements(By.CSS_SELECTOR, "input[type='text']")

print("Number of text inputs found:", len(text_inputs))

for index, element in enumerate(text_inputs, start=1):
    print(f"Input {index}: name = {element.get_attribute('name')}")

driver.quit()