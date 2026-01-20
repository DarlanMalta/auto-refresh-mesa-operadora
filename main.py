from selenium import webdriver
import time

URL_PAINEL = "http://192.168.88.195/painel/index.php?action=listar"
URL_MESA = "http://192.168.88.195/mesa/index.php"
INTERVALO = 8

driver = webdriver.Chrome()

print("Abrindo painel para login...")
driver.get(URL_PAINEL)

input("Faça o login MANUALMENTE e pressione ENTER...")

print("Indo para Mesa Operadora...")
driver.get(URL_MESA)

while True:
    time.sleep(INTERVALO)
    driver.get(URL_MESA)
    print("Mesa Operadora atualizada")
