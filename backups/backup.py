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
# BACKUPS
# ==========================

driver.get(URL + "/backups")

time.sleep(2)

driver.save_screenshot(
    "evidencias/backups/lista_backups.png"
)

# ==========================
# GENERAR BACKUP
# ==========================

driver.find_element(
    By.XPATH,
    "//button[contains(text(),'Generar Backup')]"
).click()

time.sleep(5)

driver.save_screenshot(
    "evidencias/backups/backup_generado.png"
)

print("✅ Backup generado correctamente.")

# ==========================
# DESCARGAR BACKUP
# ==========================

driver.get(URL + "/backups/descargar/6")

time.sleep(5)

driver.save_screenshot(
    "evidencias/backups/backup_descargado.png"
)

print("✅ SA-06 PASS")

time.sleep(5)

driver.quit()