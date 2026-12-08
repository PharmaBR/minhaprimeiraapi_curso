# GitHub neste curso

O GitHub é onde o código mora, com histórico. Aqui ele aparece em três momentos.

## 1. No começo: pegar o projeto

1. Crie sua conta em https://github.com (vai pedir confirmação por e-mail).
2. Abra o repositório do curso e clique em **Fork**. Agora existe uma cópia sua:
   `github.com/SEU-USUARIO/minhaprimeiraapi_curso`.
3. No **seu** fork, clique no botão verde **Code** e escolha um caminho:

| Caminho | Quando usar | Como |
|---|---|---|
| Download ZIP | Python funciona na sua máquina | **Code → Download ZIP**, extraia e abra a pasta |
| git clone | Você tem o git instalado | `git clone https://github.com/SEU-USUARIO/minhaprimeiraapi_curso.git` |
| Codespaces | Nada instala na sua máquina | **Code → Codespaces → Create codespace on main** |

## 2. No meio: ler a história do projeto

No repositório do curso, troque o ramo de `main` para `gabarito` e abra **Commits**.
Cada commit é um passo da aula. Clique em um deles para ver exatamente o que mudou:
linhas verdes entraram, linhas vermelhas saíram.

Vocabulário mínimo:

| Palavra | O que é |
|---|---|
| Repositório | A pasta do projeto, com todo o histórico |
| Commit | Uma foto do projeto num momento, com uma mensagem |
| Branch (ramo) | Uma linha de trabalho paralela |
| Tag | Um nome fixo para um commit (aqui: `passo-1` a `passo-5`) |
| Fork | A sua cópia de um repositório de outra pessoa |
| Push | Enviar seus commits para o GitHub |

## 3. No fim: publicar a sua API

Escolha o caminho que combina com o jeito que você trabalhou.

**Pelo navegador (não precisa de git):**

1. No seu fork, abra o arquivo `main.py` e clique no lápis (**Edit**), ou use
   **Add file → Upload files** e arraste o seu `main.py` e o `test_api.py`.
2. Em **Commit changes**, escreva uma mensagem que diga o que mudou, por exemplo:
   `Adiciona rotas de radares e testes`.
3. Confirme. Abra **Commits** e veja o seu nome na história.

**Pelo Codespaces:**

1. Abra o painel **Source Control** (o ícone de ramificação na barra lateral).
2. Escreva a mensagem, clique em **Commit** e depois em **Sync Changes**.

**Pelo terminal (se tiver git):**

```
git add main.py test_api.py
git commit -m "Adiciona rotas de radares e testes"
git push
```

## O que nunca vai para o GitHub

Senhas, chaves de API e a pasta `.venv`. O arquivo `.gitignore` já cuida da `.venv`.
