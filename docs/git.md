# Roteiro prático de Git

Executar dentro da pasta do projeto:

```bash
git init
git add .
git commit -m "PDI: estrutura inicial de automacao QA"
git branch feature/testes-login
git switch feature/testes-login
# Faça uma pequena alteração/documentação e salve.
git add .
git commit -m "Adiciona melhoria nos testes de login"
git switch main
git merge feature/testes-login
git log --oneline --graph --all
```

Se a branch principal do seu Git estiver nomeada `master`, use `master` no lugar de `main`. Para publicar em um repositório remoto, crie o repositório no GitHub e siga a URL fornecida pelo próprio GitHub:

```bash
git remote add origin URL_DO_SEU_REPOSITORIO
git push -u origin main
```
