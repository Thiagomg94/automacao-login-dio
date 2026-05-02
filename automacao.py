from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from dotenv import load_dotenv
import os

def carregar_credenciais() -> tuple[str, str]:
    """Carrega as credenciais do arquivo .env e valida se estão presentes."""

    load_dotenv()
    email = os.getenv("EMAIL")
    senha = os.getenv("SENHA")

    if not email or not senha:
        raise ValueError("Credenciais não encontradas. Verifique o arquivo .env.")

    return email, senha

def configurar_driver() -> webdriver.Chrome:
    """Configura e retorna uma instância do driver do Chrome."""
    options = Options()
    options.add_experimental_option("detach", True)
    options.add_argument("--start-maximized") 

    return webdriver.Chrome(service=Service(), options=options)

def realizar_login(driver: webdriver.Chrome, email: str, senha: str) -> None:
    """Acessa o site da DIO e realiza o login com as credenciais fornecidas."""
    wait = WebDriverWait(driver, 10)

    driver.get("https://www.dio.me/")

    # Aguarda o botão de login estar clicável antes de interagir
    botao_login = wait.until(
        EC.element_to_be_clickable((By.XPATH, '//*[@id="__next"]/nav/header/div[1]/a[1]'))
    )
    botao_login.click()

    # Aguarda os campos do formulário estarem disponíveis
    wait.until(EC.presence_of_element_located((By.ID, "username"))).send_keys(email)
    wait.until(EC.presence_of_element_located((By.ID, "password"))).send_keys(senha)
    wait.until(EC.element_to_be_clickable((By.ID, "kc-form-buttons"))).click()

def main():
    email, senha = carregar_credenciais()
    driver = configurar_driver()

    try:
        realizar_login(driver, email, senha)
    except Exception as e:
        print(f"Ocorreu um erro: {e}")
        driver.quit()

if __name__ == "__main__":
    main()