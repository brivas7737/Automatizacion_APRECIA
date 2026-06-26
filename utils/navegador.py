from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


def iniciar_navegador():

    opciones = webdriver.ChromeOptions()

    opciones.add_argument("--start-maximized")

    driver = webdriver.Chrome(

        service=Service(
            ChromeDriverManager().install()
        ),

        options=opciones

    )

    return driver