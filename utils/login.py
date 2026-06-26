from selenium.webdriver.common.by import By

from utils.configuracion import *
from utils.esperas import (
    esperar_click,
    esperar_visible,
    esperar_url
)

def iniciar_sesion(driver):

    driver.get(URL)

    esperar_click(
        driver,
        "//a[contains(text(),'Iniciar Sesión')]"
    ).click()

    esperar_visible(
        driver,
        "//input[@name='email']"
    ).send_keys(EMAIL)

    esperar_visible(
        driver,
        "//input[@name='password']"
    ).send_keys(PASSWORD)

    esperar_click(
        driver,
        "//button[@type='submit']"
    ).click()

    esperar_url(
        driver,
        "/dashboard"
    )

    print("✅ Login correcto")