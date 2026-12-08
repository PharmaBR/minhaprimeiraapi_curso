# Passo 4: desenvolvendo com IA

A IA escreve rápido. Quem responde pelo código é você. Por isso a ordem é:
**contrato → testes → código → revisão**.

Use qualquer assistente de IA que você tenha no navegador. Em cada prompt, cole junto
o conteúdo dos arquivos indicados.

## Prompt 1: testes a partir do contrato

> Você é um desenvolvedor Python. Abaixo estão o contrato de uma API (CONTRATO.md) e o
> código atual (main.py), feito com FastAPI. Os dados ficam numa lista de dicionários
> chamada `RADARES`, carregada pela função `carregar_radares()` do módulo `dados`.
>
> Escreva o arquivo `test_api.py` com pytest e `fastapi.testclient.TestClient`, com um
> teste de sucesso e um de erro para cada uma das rotas 1 a 5 do contrato. Antes de cada
> teste, restaure os dados com `main.RADARES[:] = carregar_radares()`.
> Não altere o main.py. Responda só com o arquivo.
>
> [cole aqui o CONTRATO.md]
>
> [cole aqui o main.py]

Salve a resposta como `test_api.py` e rode `python -m pytest -q`.
**Os testes de PUT, DELETE e do filtro devem falhar.** É o esperado: o código ainda não existe.

## Prompt 2: o código que faz os testes passarem

> Agora implemente no main.py o que falta do contrato: o filtro `via` na rota 1, a rota 4
> (PUT) e a rota 5 (DELETE). Mantenha o estilo do código que já existe: lista de
> dicionários, funções simples, nomes em português. Não adicione banco de dados nem
> bibliotecas novas. Responda com o main.py completo.

Substitua o `main.py`, rode `python -m pytest -q` de novo e veja tudo passar.

## Prompt 3: peça para a IA se explicar

> Explique, linha por linha, a função do DELETE. O que acontece se dois clientes
> removerem o mesmo radar ao mesmo tempo? E se a lista estiver vazia no POST?

## Revisão: o que conferir antes de aceitar

- [ ] Cada rota devolve o status que o contrato manda (201 no POST, 204 no DELETE)?
- [ ] Os erros do contrato existem (404 e 422)?
- [ ] O `id` continua sendo definido pelo servidor?
- [ ] Apareceu alguma biblioteca que ninguém pediu?
- [ ] Você consegue explicar cada linha para o colega do lado?
- [ ] `python -m pytest -q` está verde?

Se a resposta a qualquer item for "não", o código não entra.
