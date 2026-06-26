from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def esperar_visible(driver, selector, tiempo=10, tipo=By.XPATH):

    return WebDriverWait(driver, tiempo).until(

        EC.visibility_of_element_located(
            (tipo, selector)
        )

    )


def esperar_click(driver, selector, tiempo=10, tipo=By.XPATH):

    return WebDriverWait(driver, tiempo).until(

        EC.element_to_be_clickable(
            (tipo, selector)
        )

    )


def esperar_url(driver, url, tiempo=10):

    return WebDriverWait(driver, tiempo).until(

        EC.url_contains(url)

    )