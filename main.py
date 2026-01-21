from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

URL_PAINEL = "http://192.168.88.195/painel/index.php?action=listar"
URL_MESA = "http://192.168.88.195/mesa/index.php"
INTERVALO = 8

driver = webdriver.Chrome()

print("Abrindo painel para login...")
driver.get(URL_PAINEL)

print("Aguardando login ser concluído...")
WebDriverWait(driver, 300).until(
    EC.url_contains("/painel/index.php")
)

print("Login detectado. Indo para Mesa Operadora...")
driver.get(URL_MESA)

while True:
    time.sleep(INTERVALO)
    driver.get(URL_MESA)
    print("Mesa Operadora atualizada")
