"""Passo 1: a API no ar e a primeira rota de leitura."""

from fastapi import FastAPI

from dados import carregar_radares

app = FastAPI(title="API de Radares do DF")

RADARES = carregar_radares()


@app.get("/")
def raiz():
    return {"mensagem": "API de Radares do DF no ar!"}


@app.get("/radares")
def listar_radares():
    return RADARES
