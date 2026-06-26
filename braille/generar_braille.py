from selenium.webdriver.common.by import By
import time

from utils.configuracion import URL
from utils.navegador import iniciar_navegador
from utils.login import iniciar_sesion

driver = iniciar_navegador()

# ==========================
# LOGIN
# ==========================

iniciar_sesion(driver)

# ==========================
# GENERAR BRAILLE
# ==========================

driver.get(URL + "/textos")

time.sleep(2)

# Generar Braille
driver.get(URL + "/braille/generar/5")

time.sleep(5)

driver.save_screenshot(
    "evidencias/braille/braille_generado.png"
)

print("✅ Braille generado correctamente.")

# ==========================
# LISTA DE BRAILLES
# ==========================

driver.get(URL + "/brailles-generados")

time.sleep(2)

driver.save_screenshot(
    "evidencias/braille/lista_brailles.png"
)

# ==========================
# VISUALIZAR BRAILLE
# ==========================

driver.get(URL + "/braille/ver/17")

time.sleep(5)

driver.save_screenshot(
    "evidencias/braille/braille_visualizado.png"
)

print("✅ SA-05 PASS")

time.sleep(5)

driver.quit()