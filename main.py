"""Passo 4 (com IA): filtro ?via=, PUT e DELETE, escritos a partir do CONTRATO.md."""

from typing import Literal, Optional

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from dados import carregar_radares

app = FastAPI(title="API de Radares do DF")

RADARES = carregar_radares()


class RadarEntrada(BaseModel):
    """O que o cliente envia para criar ou substituir um radar."""

    via: str = Field(min_length=2)
    sentido: str = Field(min_length=2)
    lat: float = Field(ge=-90, le=90)
    lon: float = Field(ge=-180, le=180)
    limite_kmh: int = Field(ge=10, le=120)
    tipo: Literal["fixo", "redutor", "avanco_sinal"]


@app.get("/")
def raiz():
    return {"mensagem": "API de Radares do DF no ar!"}


@app.get("/radares")
def listar_radares(via: Optional[str] = None):
    if via is None:
        return RADARES
    return [radar for radar in RADARES if via.lower() in radar["via"].lower()]


@app.get("/radares/{radar_id}")
def buscar_radar(radar_id: int):
    for radar in RADARES:
        if radar["id"] == radar_id:
            return radar
    raise HTTPException(status_code=404, detail="Radar não encontrado")


@app.post("/radares", status_code=201)
def criar_radar(entrada: RadarEntrada):
    novo = entrada.model_dump()
    novo["id"] = max(radar["id"] for radar in RADARES) + 1
    RADARES.append(novo)
    return novo


@app.put("/radares/{radar_id}")
def substituir_radar(radar_id: int, entrada: RadarEntrada):
    for posicao, radar in enumerate(RADARES):
        if radar["id"] == radar_id:
            atualizado = entrada.model_dump()
            atualizado["id"] = radar_id
            RADARES[posicao] = atualizado
            return atualizado
    raise HTTPException(status_code=404, detail="Radar não encontrado")


@app.delete("/radares/{radar_id}", status_code=204)
def remover_radar(radar_id: int):
    for posicao, radar in enumerate(RADARES):
        if radar["id"] == radar_id:
            del RADARES[posicao]
            return
    raise HTTPException(status_code=404, detail="Radar não encontrado")
