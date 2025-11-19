import time

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By

def login():
    driver = webdriver.Chrome()
    driver.get("https://www.saucedemo.com/")
    driver.maximize_window()
    driver.find_element(By.ID, 'user-name').send_keys("standard_user")
    driver.find_element(By.ID, 'password').send_keys("secret_sauce")
    driver.find_element(By.ID, 'login-button').click()
    time.sleep(3)
    return driver

def test_title_positive():
    driver = login()
    Title = driver.find_element(By.XPATH, "//div[text()='Swag Labs']").text
    assert Title == "Swag Labs", "The title is incorrect"
    print(Title)
    driver.quit()


def test_title_negative():
    driver = login()
    Title = driver.find_element(By.XPATH, "//div[text()='Swag Labs']").text
    assert Title != "wrong", "The title is incorrect"
    print(Title)
    driver.quit()
def  test_homepage_url_positive():

    driver = webdriver.Chrome()
    driver.get("https://www.saucedemo.com/")
    driver.maximize_window()
    url=driver.current_url
    assert url == "https://www.saucedemo.com/", "The url is incorrect"
    driver.quit()

def test_homepage_url_negative():
    driver = webdriver.Chrome()
    driver.get("https://www.saucedemo.com/")
    driver.maximize_window()
    url=driver.current_url
    assert url != "https://www.femo.com/", "The url is incorrect"
    driver.quit()

def test_dashboard_positive():
    driver=login()
    webURL=driver.current_url
    assert webURL == "https://www.saucedemo.com/inventory.html", "The url is incorrect"
    driver.quit()

def test_dashboard_negative():
    driver=login()
    webURL=driver.current_url
    assert webURL != "https://www.demo.com/intory.html", "The url is incorrect"
    driver.quit()