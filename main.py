"""Sua primeira API: radares do DF.

Comece por aqui. Rode com:

    python -m uvicorn main:app --reload

e abra http://127.0.0.1:8000/docs no navegador.
"""

from fastapi import FastAPI

from dados import carregar_radares

app = FastAPI(title="API de Radares do DF")

RADARES = carregar_radares()


# PASSO 1: crie a rota GET / e a rota GET /radares


# PASSO 2: crie a rota GET /radares/{radar_id} (com 404 quando não existir)


# PASSO 3: crie a rota POST /radares (com um modelo Pydantic)


# PASSO 4 (com IA): testes, PUT, DELETE e o filtro ?via=


# PASSO 5: GET /radares/proximos
