import pytest
import os
from selenium.webdriver.common.by import By
from selenium.webdriver.common.alert import Alert
import time

@pytest.mark.usefixtures("setup_driver")
class TestMediccite:
    # TRUCO: Abre el archivo localmente
    def abrir_app(self):
        path = os.path.abspath("index.html")
        self.driver.get(f"file:///{path}")

    # 1. Login Exitoso
    def test_login_ok(self):
        self.abrir_app()
        self.driver.find_element(By.ID, "username").send_keys("admin")
        self.driver.find_element(By.ID, "password").send_keys("1234")
        self.driver.find_element(By.ID, "btn-login").click()
        assert self.driver.find_element(By.ID, "dashboard-view").is_displayed()

    # 2. Login Fallido (Prueba Negativa)
    def test_login_error(self):
        self.abrir_app()
        self.driver.find_element(By.ID, "username").send_keys("admin")
        self.driver.find_element(By.ID, "password").send_keys("mal")
        self.driver.find_element(By.ID, "btn-login").click()
        msg = self.driver.find_element(By.ID, "login-msg").text
        assert "Credenciales inválidas" in msg

    # 3. Crear Paciente (Happy Path)
    def test_crear(self):
        self.test_login_ok() # Reusa el login
        self.driver.find_element(By.ID, "nombre").send_keys("Juan Perez")
        self.driver.find_element(By.ID, "cedula").send_keys("001")
        self.driver.find_element(By.ID, "btn-guardar").click()
        tabla = self.driver.find_element(By.ID, "lista-body").text
        assert "Juan Perez" in tabla

    # 4. Prueba de Limite (Nombre largo)
    def test_limite_nombre(self):
        self.test_login_ok()
        largo = "A" * 60 
        self.driver.find_element(By.ID, "nombre").send_keys(largo)
        self.driver.find_element(By.ID, "cedula").send_keys("999")
        self.driver.find_element(By.ID, "btn-guardar").click()
        alerta = self.driver.find_element(By.ID, "alert-msg").text
        assert "Nombre muy largo" in alerta

    # 5. Eliminar (Con alerta)
    def test_eliminar(self):
        self.test_crear() # Crea uno primero
        self.driver.find_element(By.CLASS_NAME, "btn-eliminar").click()
        Alert(self.driver).accept() # Acepta el popup
        time.sleep(1)
        msj = self.driver.find_element(By.ID, "alert-msg").text
        assert "Eliminado correctamente" in msj