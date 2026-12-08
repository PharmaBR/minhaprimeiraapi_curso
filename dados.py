"""Carrega os radares do arquivo CSV. Este arquivo já vem pronto: não precisa mexer."""

import csv
from pathlib import Path

ARQUIVO = Path(__file__).parent / "radares.csv"


def carregar_radares() -> list:
    """Devolve uma lista de dicionários, um por radar."""
    radares = []
    with open(ARQUIVO, encoding="utf-8", newline="") as arquivo:
        for linha in csv.DictReader(arquivo):
            radares.append(
                {
                    "id": int(linha["id"]),
                    "via": linha["via"],
                    "sentido": linha["sentido"],
                    "lat": float(linha["lat"]),
                    "lon": float(linha["lon"]),
                    "limite_kmh": int(linha["limite_kmh"]),
                    "tipo": linha["tipo"],
                }
            )
    return radares
