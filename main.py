"""Passo 2: buscar um radar pelo id e responder 404 quando ele não existe."""

from fastapi import FastAPI, HTTPException

from dados import carregar_radares

app = FastAPI(title="API de Radares do DF")

RADARES = carregar_radares()


@app.get("/")
def raiz():
    return {"mensagem": "API de Radares do DF no ar!"}


@app.get("/radares")
def listar_radares():
    return RADARES


@app.get("/radares/{radar_id}")
def buscar_radar(radar_id: int):
    for radar in RADARES:
        if radar["id"] == radar_id:
            return radar
    raise HTTPException(status_code=404, detail="Radar não encontrado")
