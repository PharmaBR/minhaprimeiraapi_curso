"""Testes escritos a partir do CONTRATO.md: um caso de sucesso e um de erro por rota.

Rode com:  python -m pytest -q
"""

import pytest
from fastapi.testclient import TestClient

import main
from dados import carregar_radares

client = TestClient(main.app)

RADAR_NOVO = {
    "via": "DF-001",
    "sentido": "Norte",
    "lat": -15.70,
    "lon": -47.85,
    "limite_kmh": 60,
    "tipo": "fixo",
}


@pytest.fixture(autouse=True)
def dados_originais():
    """Antes de cada teste, volta a lista de radares ao estado do CSV."""
    main.RADARES[:] = carregar_radares()


# GET /radares
def test_listar_devolve_200_e_uma_lista():
    resposta = client.get("/radares")
    assert resposta.status_code == 200
    assert len(resposta.json()) == 24


def test_filtro_por_via_devolve_so_a_via_pedida():
    resposta = client.get("/radares", params={"via": "eptg"})
    assert resposta.status_code == 200
    radares = resposta.json()
    assert len(radares) == 3
    assert all("EPTG" in radar["via"] for radar in radares)


def test_filtro_sem_resultado_devolve_lista_vazia():
    resposta = client.get("/radares", params={"via": "via que nao existe"})
    assert resposta.status_code == 200
    assert resposta.json() == []


# GET /radares/{id}
def test_buscar_por_id_devolve_o_radar():
    resposta = client.get("/radares/1")
    assert resposta.status_code == 200
    assert resposta.json()["id"] == 1


def test_buscar_id_inexistente_devolve_404():
    resposta = client.get("/radares/9999")
    assert resposta.status_code == 404


def test_buscar_id_que_nao_e_numero_devolve_422():
    resposta = client.get("/radares/abc")
    assert resposta.status_code == 422


# POST /radares
def test_criar_devolve_201_com_id_novo():
    resposta = client.post("/radares", json=RADAR_NOVO)
    assert resposta.status_code == 201
    criado = resposta.json()
    assert criado["id"] == 25
    assert client.get("/radares/25").status_code == 200


def test_criar_com_limite_invalido_devolve_422():
    corpo = dict(RADAR_NOVO, limite_kmh=500)
    resposta = client.post("/radares", json=corpo)
    assert resposta.status_code == 422


def test_criar_sem_campo_obrigatorio_devolve_422():
    corpo = dict(RADAR_NOVO)
    del corpo["via"]
    resposta = client.post("/radares", json=corpo)
    assert resposta.status_code == 422


# PUT /radares/{id}
def test_substituir_devolve_200_e_mantem_o_id():
    resposta = client.put("/radares/1", json=RADAR_NOVO)
    assert resposta.status_code == 200
    assert resposta.json()["id"] == 1
    assert client.get("/radares/1").json()["via"] == "DF-001"


def test_substituir_id_inexistente_devolve_404():
    resposta = client.put("/radares/9999", json=RADAR_NOVO)
    assert resposta.status_code == 404


# DELETE /radares/{id}
def test_remover_devolve_204_e_o_radar_some():
    resposta = client.delete("/radares/1")
    assert resposta.status_code == 204
    assert client.get("/radares/1").status_code == 404


def test_remover_id_inexistente_devolve_404():
    resposta = client.delete("/radares/9999")
    assert resposta.status_code == 404


# GET /radares/proximos
# Ponto de referência dos testes: a Rodoviária do Plano Piloto.
RODOVIARIA = {"lat": -15.7938, "lon": -47.8828}


def test_proximos_devolve_so_os_radares_dentro_do_raio_em_ordem():
    resposta = client.get("/radares/proximos", params=RODOVIARIA)
    assert resposta.status_code == 200
    radares = resposta.json()
    assert [radar["id"] for radar in radares] == [6, 5]
    assert radares[0]["distancia_km"] <= radares[1]["distancia_km"] <= 2


def test_proximos_com_raio_maior_devolve_mais_radares():
    resposta = client.get("/radares/proximos", params=dict(RODOVIARIA, raio_km=50))
    assert resposta.status_code == 200
    assert len(resposta.json()) == 24


def test_proximos_sem_lat_e_lon_devolve_422():
    resposta = client.get("/radares/proximos")
    assert resposta.status_code == 422


def test_proximos_com_raio_zero_devolve_422():
    resposta = client.get("/radares/proximos", params=dict(RODOVIARIA, raio_km=0))
    assert resposta.status_code == 422
