import os
import pytest
from selenium import webdriver

# Déclaration d'une fixture pytest paramétrée.
# Chaque test utilisant cette fixture sera exécuté
# une fois pour chacun des trois navigateurs.
@pytest.fixture(params=["chrome", "firefox", "edge"])
def driver(request):

    # Récupération du paramètre courant transmis par pytest.
    # request.param contient "chrome", "firefox" ou "edge".
    browser = request.param

    # Dictionnaire associant chaque navigateur à sa classe de configuration Selenium (Options).
    options_map = {
        "chrome": webdriver.ChromeOptions,
        "firefox": webdriver.FirefoxOptions,
        "edge": webdriver.EdgeOptions,
    }

    # Instanciation de la classe Options correspondant au navigateur demandé.
    # Ces options permettent notamment de définir les Capabilities transmises à Selenium Grid.
    options = options_map[browser]()

    # Récupération de l'adresse du Selenium Grid depuis la variable d'environnement SELENIUM_GRID_URL.
    # Si cette variable n'est pas définie, utilisation de l'adresse IP et du port par défaut.
    grid_url = os.getenv("SELENIUM_GRID_URL", "http://192.168.0.2:4444")

    # Demande de création d'une session WebDriver distante.
    # Selenium Grid recherche un Slot disponible sur un Node compatible avec les Capabilities demandées.
    # Le navigateur est exécuté sur le Node et non directement sur la machine exécutant le script Python.
    instance = webdriver.Remote(command_executor=grid_url, options=options)

    try:
        # Définition du délai maximal de chargement d'une page.
        # Au-delà de 20 secondes, Selenium lève une TimeoutException.
        instance.set_page_load_timeout(20)

        # Affichage du nom et de la version réelle du navigateur utilisés pour cette session.
        # Ces informations proviennent des Capabilities retournées par Selenium lors de la création de la session.
        print(
            f"\n[WORKER] {os.getenv('PYTEST_XDIST_WORKER', 'master')}"
            f"\n[PID] {os.getpid()}"
            f"\n[SESSION] {instance.session_id}"
            f"\n[NAVIGATEUR] {instance.capabilities['browserName']}"
            f"\n[VERSION] {instance.capabilities['browserVersion']}"
        )

        # Mise à disposition de l'instance WebDriver au cas de test.
        # L'exécution de la fixture est suspendue pendant le test.
        yield instance

    finally:
        # Reprise de l'exécution de la fixture après le test, même si celui-ci échoue sur une assertion.
        # Fermeture du navigateur et destruction de la session.
        # Le Slot occupé sur le Node redevient disponible.
        instance.quit()