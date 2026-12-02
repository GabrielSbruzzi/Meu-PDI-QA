import pytest


@pytest.fixture
def driver():
    # Importação dentro da fixture: testes unitários não precisam do Selenium.
    from selenium import webdriver
    from selenium.webdriver.chrome.options import Options

    options = Options()
    # Para visualizar o navegador, mantenha headless desativado.
    # Para executar sem abrir janela, descomente a linha abaixo:
    # options.add_argument("--headless=new")
    options.add_argument("--window-size=1440,1000")
    options.add_argument("--disable-notifications")

    browser = webdriver.Chrome(options=options)
    browser.implicitly_wait(2)
    yield browser
    browser.quit()
