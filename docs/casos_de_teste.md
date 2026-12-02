# Casos de teste estruturados

## CT01 — Validar login com credenciais válidas [POSITIVO]
- **Objetivo:** confirmar que um usuário válido consegue acessar o sistema.
- **Pré-condições:** site SauceDemo disponível; usuário de demonstração ativo; navegador aberto.
- **Dados:** usuário `standard_user`; senha `secret_sauce`.
- **Passos:**
  1. Acessar https://www.saucedemo.com/.
  2. Informar o usuário válido.
  3. Informar a senha válida.
  4. Acionar Login.
- **Resultado esperado:** usuário autenticado e tela de produtos apresentada com título `Products`.

## CT02 — Validar login com senha incorreta [NEGATIVO]
- **Objetivo:** impedir autenticação com senha inválida.
- **Pré-condições:** site SauceDemo disponível; página de login apresentada.
- **Dados:** usuário `standard_user`; senha `senha_incorreta`.
- **Passos:**
  1. Acessar a página de login.
  2. Informar o usuário válido.
  3. Informar uma senha incorreta.
  4. Acionar Login.
- **Resultado esperado:** acesso não realizado e mensagem de erro informando divergência de usuário/senha.

## CT03 — Validar login com usuário inválido [NEGATIVO]
- **Objetivo:** impedir autenticação de usuário não cadastrado.
- **Pré-condições:** site SauceDemo disponível; página de login apresentada.
- **Dados:** usuário `usuario_invalido`; senha `secret_sauce`.
- **Passos:**
  1. Acessar a página de login.
  2. Informar usuário inexistente.
  3. Informar a senha de demonstração.
  4. Acionar Login.
- **Resultado esperado:** acesso não realizado e mensagem de erro informando divergência de usuário/senha.

# Técnicas de teste aplicadas à regra de quantidade

Regra demonstrativa: quantidade inteira entre 1 e 100, sem ultrapassar o estoque disponível.

- **Partição de equivalência válida:** valores de 1 a 100, desde que haja estoque suficiente. Exemplo: 20.
- **Partições inválidas:** menor que 1; maior que 100; maior que o estoque; valor não inteiro; estoque negativo.
- **Análise de valor limite:** testar 0, 1, 100 e 101. Os valores 1 e 100 são aceitos quando o estoque permite; 0 e 101 são rejeitados.
