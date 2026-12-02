# Meu PDI QA — Automação

Projeto prático que reúne as entregas do PDI de 12 semanas.

## Requisitos
- Python 3.10 ou superior
- Google Chrome instalado
- Git (opcional para versionamento)

## Preparar o ambiente

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux/macOS:
source .venv/bin/activate

pip install -r requirements.txt
```

## Executar todos os testes

```bash
pytest
```

Executar somente a regra de negócio:

```bash
pytest tests/test_order_rules.py
```

Executar os testes web:

```bash
pytest tests/test_login.py
```

Os testes web acessam https://www.saucedemo.com/ e precisam de internet. Credenciais públicas de demonstração:
- Usuário válido: `standard_user`
- Senha: `secret_sauce`
- Usuário inválido para teste negativo: `invalid_user`

## Estrutura

- `src/order_rules.py`: regra de negócio simples para validação de quantidade.
- `tests/test_order_rules.py`: testes unitários e valores-limite.
- `pages/login_page.py`: Page Object da tela de login.
- `tests/test_login.py`: testes automatizados de login.
- `docs/`: explicações, casos de teste e plano de execução.

## Observações
O site SauceDemo é um ambiente público de demonstração, não é o ambiente da Renner. Não utilizar dados reais, credenciais corporativas ou informações de clientes. Para adaptar ao projeto de trabalho, trocar a URL e os seletores somente com autorização e usando ambiente de testes.
