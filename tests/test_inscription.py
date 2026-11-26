from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Adresse visible depuis les conteneurs Selenium Grid (pas localhost !)
URL = "http://demo-web/"


def test_titre_page(driver):
    driver.get(URL)
    assert driver.title == "Application de démonstration QA"


def test_inscription_valide(driver):
    driver.get(URL)
    driver.find_element(By.ID, "nom").send_keys("Alice")
    driver.find_element(By.ID, "email").send_keys("alice@example.org")
    driver.find_element(By.ID, "envoyer").click()
    message = WebDriverWait(driver, 5).until(
        EC.text_to_be_present_in_element(
            (By.ID, "confirmation"), "Inscription confirmée pour Alice"
        )
    )
    assert message


def test_inscription(driver):
    driver.get("http://host.docker.internal:84")
    titre = driver.find_element(By.TAG_NAME, "h1").text
    assert titre == "Formulaire d'inscription"
    print(f"[SUCCÈS] Test validé sur " f"{driver.capabilities['browserName']}")
