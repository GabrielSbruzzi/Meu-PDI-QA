# PDI QA — Automação com Python, Selenium e Pytest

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

O Selenium Manager (incluído nas versões atuais do Selenium) tenta localizar/baixar o driver compatível automaticamente. O pacote `webdriver-manager` também está listado para ambientes em que seja necessário gerenciar o driver manualmente.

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

## Evidências para o PDI
Após executar `pytest`, salvar a captura do terminal com o resultado. Para os testes web, também é possível demonstrar a execução em navegador. O resultado depende de internet, disponibilidade do site e configuração local do Chrome.
