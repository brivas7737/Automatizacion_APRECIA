from selenium.webdriver.common.by import By

from utils.configuracion import *
from utils.navegador import iniciar_navegador
from utils.esperas import (
    esperar_click,
    esperar_visible,
    esperar_url
)


driver = iniciar_navegador()

driver.get(URL)

# -----------------------------
# Página principal
# -----------------------------

esperar_click(

    driver,

    "//a[contains(text(),'Iniciar Sesión')]"

).click()

# -----------------------------
# Login
# -----------------------------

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

# -----------------------------
# Verificación
# -----------------------------

esperar_url(

    driver,

    "/dashboard"

)

import time

driver.save_screenshot(

    "evidencias/login/login_correcto.png"

)

print("✅ Login realizado correctamente.")

time.sleep(5)

driver.quit()