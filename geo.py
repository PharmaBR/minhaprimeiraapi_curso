"""Distância entre dois pontos da Terra. Este arquivo já vem pronto: não precisa mexer."""

from math import asin, cos, radians, sin, sqrt

RAIO_DA_TERRA_KM = 6371.0


def distancia_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Distância em quilômetros entre (lat1, lon1) e (lat2, lon2), pela fórmula de haversine."""
    d_lat = radians(lat2 - lat1)
    d_lon = radians(lon2 - lon1)
    a = sin(d_lat / 2) ** 2 + cos(radians(lat1)) * cos(radians(lat2)) * sin(d_lon / 2) ** 2
    return 2 * RAIO_DA_TERRA_KM * asin(sqrt(a))
