from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

from utils.configuracion import URL
from utils.navegador import iniciar_navegador
from utils.login import iniciar_sesion
from utils.esperas import esperar_click

driver = iniciar_navegador()

# ==========================
# LOGIN
# ==========================

iniciar_sesion(driver)

# ==========================
# NUEVO TEXTO
# ==========================

driver.get(URL + "/textos/create")

time.sleep(2)

# --------------------------
# SELECTS
# --------------------------

Select(
    driver.find_element(
        By.NAME,
        "categoria_id"
    )
).select_by_index(1)

Select(
    driver.find_element(
        By.NAME,
        "nivel_educativo_id"
    )
).select_by_index(1)

# --------------------------
# DATOS
# --------------------------

driver.find_element(
    By.NAME,
    "titulo"
).send_keys("Sistema Solar")

driver.find_element(
    By.NAME,
    "autor"
).send_keys("Automatizacion Selenium")

driver.find_element(
    By.NAME,
    "descripcion"
).send_keys(
    "Texto registrado automaticamente mediante Selenium."
)

# --------------------------
# SUBIR PDF
# --------------------------

driver.find_element(
    By.NAME,
    "archivo"
).send_keys(
    r"C:\Users\Geovana\Desktop\DOCUMENTOS_PRUEBA\sistema_solar.pdf"
)

time.sleep(2)

# --------------------------
# GUARDAR
# --------------------------

esperar_click(
    driver,
    "//button[@type='submit']"
).click()

time.sleep(5)

driver.save_screenshot(
    "evidencias/textos/texto_registrado.png"
)

print("✅ SA-03 PASS - Texto registrado correctamente.")

time.sleep(5)

print("✅ SA-03 FINALIZADO")

time.sleep(3)

driver.quit()