import time

from selenium import webdriver
from selenium.webdriver.common.by import By


driver = webdriver.Chrome()
driver.get("https://www.saucedemo.com/")
driver.maximize_window()
driver.find_element(By.ID, 'user-name').send_keys("standard_user")
driver.find_element(By.ID, 'password').send_keys("secret_sauce")
driver.find_element(By.ID, 'login-button').click()
time.sleep(3)

Title=driver.find_element(By.XPATH,"//div[text()='Swag Labs']").text
print(Title)


url=driver.current_url
print(url)

text =driver.find_element(By.TAG_NAME,"html").text
print(text)

with open("Webpage_task_11.txt", "w", encoding="utf-8") as file:
 file.write(text)


