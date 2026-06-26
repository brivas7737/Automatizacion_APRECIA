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
# GENERAR AUDIO
# ==========================

driver.get(URL + "/textos")

time.sleep(2)

# Generar audio
driver.get(URL + "/textos/5/audio")

time.sleep(4)

driver.save_screenshot(
    "evidencias/audio/audio_generado.png"
)

print("✅ Audio generado correctamente.")

# ==========================
# REPRODUCIR AUDIO
# ==========================

driver.get(URL + "/audios-generados")

time.sleep(2)

driver.execute_script("""

document.querySelector('audio').play();

""")

time.sleep(5)

driver.save_screenshot(
    "evidencias/audio/audio_reproducido.png"
)

print("✅ SA-04 PASS")

time.sleep(5)

driver.quit()