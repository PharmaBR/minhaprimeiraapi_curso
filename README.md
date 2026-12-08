# Sua primeira API: radares do DF

Minicurso de 3 horas. Você sai daqui com uma API em Python (FastAPI) que lista, busca,
cria, altera e remove radares, com testes automatizados e o código publicado no seu GitHub.

> **Aviso sobre os dados:** o arquivo `radares.csv` é um conjunto de **exemplo, fictício**,
> criado para a aula. As posições são aproximadas e não servem para dirigir.

## O que tem aqui

| Arquivo | Para que serve |
|---|---|
| `main.py` | **Onde você trabalha.** Começa quase vazio |
| `CONTRATO.md` | O contrato da API: rotas, entradas, status e erros |
| `PROMPTS.md` | Os prompts e a lista de revisão do passo com IA |
| `GITHUB.md` | Como pegar o projeto e como publicar o seu |
| `dados.py`, `geo.py` | Código de apoio, já pronto |
| `radares.csv` | Os 24 radares de exemplo |
| `checkpoints/` | O `main.py` pronto de cada passo, para quem ficou para trás |
| `colab/primeira_api.ipynb` | A mesma aula dentro do Google Colab |

## Preparar o ambiente

Escolha **um** caminho. Se o primeiro não funcionar em 10 minutos, pule para o próximo.

### Caminho A: na sua máquina (Windows)

Abra o PowerShell dentro da pasta do projeto e rode:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload
```

Abra http://127.0.0.1:8000/docs no navegador.

| Se aparecer | Faça |
|---|---|
| `python` não é reconhecido | Use `py` no lugar de `python` |
| "a execução de scripts foi desabilitada" | Rode `Set-ExecutionPolicy -Scope Process Bypass` e ative de novo |
| Erro de permissão no `pip install` | Confirme que a `.venv` está ativa (aparece `(.venv)` no começo da linha) |

No Mac ou no Linux, a ativação é `source .venv/bin/activate` e o comando é `python3`.

### Caminho B: GitHub Codespaces (só navegador)

No seu fork: **Code → Codespaces → Create codespace on main**. Quando o terminal abrir:

```bash
python -m uvicorn main:app --reload
```

O Codespaces oferece abrir a porta 8000 no navegador. Acrescente `/docs` ao endereço.

### Caminho C: Google Colab (só navegador)

Abra, trocando `SEU-USUARIO` pelo seu usuário do GitHub:

```
https://colab.research.google.com/github/SEU-USUARIO/minhaprimeiraapi_curso/blob/main/colab/primeira_api.ipynb
```

No Colab não há servidor nem `/docs`: você faz as requisições por código, uma por linha.

## Os passos

| Passo | O que você faz | Pronto quando |
|---|---|---|
| 0 | Fork do repositório e ambiente rodando | `/docs` abre |
| 1 | `GET /` e `GET /radares` | A lista com 24 radares aparece |
| 2 | `GET /radares/{id}` | `/radares/1` dá 200 e `/radares/999` dá 404 |
| 3 | `POST /radares` com Pydantic | Criar dá 201; `limite_kmh: 500` dá 422 |
| 4 | Com IA: testes, filtro `?via=`, PUT e DELETE | `python -m pytest -q` verde |
| 5 | `GET /radares/proximos` | A Rodoviária devolve 2 radares a até 2 km |
| 6 | Commit no seu GitHub | Seu commit aparece no histórico |

## Ficou para trás?

Copie o `main.py` do passo anterior por cima do seu:

```powershell
copy checkpoints\passo-2\main.py main.py
```

Os passos 4 e 5 também trazem o `test_api.py`.

## Fazendo requisições sem o /docs

No PowerShell, use `curl.exe` (com `.exe`):

```powershell
curl.exe http://127.0.0.1:8000/radares/1
curl.exe -X POST http://127.0.0.1:8000/radares -H "Content-Type: application/json" -d '{\"via\":\"DF-001\",\"sentido\":\"Norte\",\"lat\":-15.7,\"lon\":-47.85,\"limite_kmh\":60,\"tipo\":\"fixo\"}'
```

## Depois do curso

- Guardar os radares num banco de dados (hoje eles somem quando o servidor reinicia).
- Exigir autenticação nas rotas que alteram dados.
- Colocar a API num servidor público.
