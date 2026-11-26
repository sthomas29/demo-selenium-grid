from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()

try:
    driver.get("http://localhost:84")
    assert driver.find_element(By.TAG_NAME, "h1").text == "Formulaire d'inscription"
    print("Test local réussi")
finally:
    driver.quit()