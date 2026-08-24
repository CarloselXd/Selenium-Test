from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Abre el navegador automáticamente
driver = webdriver.Chrome()

# Abrimos una página pública de pruebas en lugar de localhost
driver.get("https://the-internet.herokuapp.com/login")

# Buscamos el campo usuario (en esta página el ID es 'username')
usuario = driver.find_element(By.ID, "username")
usuario.send_keys("tomsmith") # Usuario de prueba

# Buscamos el campo password (en esta página el ID es 'password')
password = driver.find_element(By.ID, "password")
password.send_keys("SuperSecretPassword!") # Contraseña de prueba

# Pausa breve para que tus ojos puedan ver los datos escritos
time.sleep(2)

# Buscamos el botón de login y hacemos clic (Paso 8 de tu guía)
boton = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
boton.click()

# Mantener abierto 5 segundos para ver el mensaje de éxito antes de cerrar
time.sleep(5)
driver.quit()