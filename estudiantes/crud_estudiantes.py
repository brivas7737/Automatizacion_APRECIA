from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

from utils.configuracion import URL
from utils.navegador import iniciar_navegador
from utils.login import iniciar_sesion
from utils.esperas import (
    esperar_click,
    esperar_visible,
    esperar_url
)

driver = iniciar_navegador()

# ==========================
# LOGIN
# ==========================

iniciar_sesion(driver)

# ==========================
# NUEVO ESTUDIANTE
# ==========================

driver.get(URL + "/estudiantes/create")

time.sleep(2)

# --------------------------
# INPUTS
# --------------------------

driver.find_element(
    By.NAME,
    "nombre"
).send_keys("AUTOMATIZACION")

driver.find_element(
    By.NAME,
    "apellido"
).send_keys("SELENIUM")

driver.find_element(
    By.NAME,
    "ci"
).send_keys("99999999")

driver.find_element(
    By.NAME,
    "rudees"
).send_keys("807300000000001")

driver.find_element(
    By.NAME,
    "fecha_nacimiento"
).send_keys("2015-01-01")

driver.find_element(
    By.NAME,
    "edad"
).send_keys("10")

driver.find_element(
    By.NAME,
    "telefono"
).send_keys("70000000")

driver.find_element(
    By.NAME,
    "correo"
).send_keys("selenium@aprecia.com")

driver.find_element(
    By.NAME,
    "direccion"
).send_keys("Prueba Automatizada")

driver.find_element(
    By.NAME,
    "codigo_estudiantil"
).send_keys("AUTO-001")

# --------------------------
# SELECT
# --------------------------

Select(
    driver.find_element(
        By.NAME,
        "paralelo_id"
    )
).select_by_index(1)

Select(
    driver.find_element(
        By.NAME,
        "institucion_id"
    )
).select_by_index(0)

Select(
    driver.find_element(
        By.NAME,
        "nivel_educativo_id"
    )
).select_by_index(0)

Select(
    driver.find_element(
        By.NAME,
        "condicion_visual_id"
    )
).select_by_index(0)

Select(
    driver.find_element(
        By.NAME,
        "programa_id"
    )
).select_by_index(0)

Select(
    driver.find_element(
        By.NAME,
        "servicio_id"
    )
).select_by_index(0)

Select(
    driver.find_element(
        By.NAME,
        "activo"
    )
).select_by_visible_text("Activo")

# --------------------------
# GUARDAR
# --------------------------

esperar_click(
    driver,
    "//button[@type='submit']"
).click()

time.sleep(5)

driver.save_screenshot(
    "evidencias/estudiantes/registro_estudiante.png"
)

print("✅ Estudiante registrado correctamente.")
# ==========================
# BUSCAR ESTUDIANTE
# ==========================

driver.get(URL + "/estudiantes")

time.sleep(2)

buscar = driver.find_element(
    By.CSS_SELECTOR,
    "input[type='search']"
)

buscar.clear()

buscar.send_keys("SELENIUM")

time.sleep(2)

driver.save_screenshot(
    "evidencias/estudiantes/busqueda_estudiante.png"
)

# ==========================
# EDITAR ESTUDIANTE
# ==========================

driver.get(URL + "/estudiantes/18/edit")

time.sleep(2)

telefono = driver.find_element(
    By.NAME,
    "telefono"
)

telefono.clear()

telefono.send_keys("78888888")

driver.find_element(
    By.XPATH,
    "//button[contains(text(),'Actualizar')]"
).click()

time.sleep(3)

driver.save_screenshot(
    "evidencias/estudiantes/estudiante_editado.png"
)

print("✅ Estudiante actualizado correctamente.")

# ==========================
# BUSCAR NUEVAMENTE
# ==========================

driver.get(URL + "/estudiantes")

time.sleep(2)

buscar = driver.find_element(
    By.CSS_SELECTOR,
    "input[type='search']"
)

buscar.clear()

buscar.send_keys("SELENIUM")

time.sleep(2)

# ==========================
# ELIMINAR ESTUDIANTE
# ==========================

driver.get(URL + "/estudiantes")

time.sleep(2)

driver.find_element(
    By.XPATH,
    "//form[contains(@action,'/estudiantes/18')]//button"
).click()

driver.switch_to.alert.accept()

time.sleep(3)

driver.save_screenshot(
    "evidencias/estudiantes/estudiante_eliminado.png"
)

print("✅ CRUD ejecutado correctamente.")

time.sleep(5)

driver.quit()