import pytest
from pages.login_page import LoginPage


@pytest.mark.web
def test_login_com_credenciais_validas(driver):
    page = LoginPage(driver).open()
    page.login("standard_user", "secret_sauce")
    assert page.products_title() == "Products"


@pytest.mark.web
def test_login_com_senha_incorreta(driver):
    page = LoginPage(driver).open()
    page.login("standard_user", "senha_incorreta")
    assert "Username and password do not match" in page.error_message()


@pytest.mark.web
def test_login_com_usuario_invalido(driver):
    page = LoginPage(driver).open()
    page.login("usuario_invalido", "secret_sauce")
    assert "Username and password do not match" in page.error_message()
