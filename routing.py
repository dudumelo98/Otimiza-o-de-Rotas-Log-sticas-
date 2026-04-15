"""
Algoritmos de otimização de rotas: TSP e VRP com OR-Tools.
"""

from collections.abc import Sequence

import numpy as np
from ortools.constraint_solver import pywrapcp, routing_enums_pb2


def _haversine_metros(a: tuple[float, float], b: tuple[float, float]) -> int:
    """Distância em linha reta sobre o elipsoide (boa aproximação para TSP/VRP sem malha viária)."""
    r = 6_371_000.0
    lat1, lon1 = np.radians(a[0]), np.radians(a[1])
    lat2, lon2 = np.radians(b[0]), np.radians(b[1])
    dlat, dlon = lat2 - lat1, lon2 - lon1
    h = np.sin(dlat / 2) ** 2 + np.cos(lat1) * np.cos(lat2) * np.sin(dlon / 2) ** 2
    return int(r * 2 * np.arcsin(np.sqrt(np.clip(h, 0.0, 1.0))))


def criar_matriz_distancias(coords: list[tuple[float, float]]) -> list[list[int]]:
    n = len(coords)
    matriz = []
    for i in range(n):
        linha = []
        for j in range(n):
            dist = _haversine_metros(coords[i], coords[j]) if i != j else 0
            linha.append(dist)
        matriz.append(linha)
    return matriz


def resolver_tsp(coords: list[tuple[float, float]], deposito: int = 0) -> list[int]:
    """
    TSP com OR-Tools. Retorna a sequência de índices da rota otimizada.
    """
    matriz = criar_matriz_distancias(coords)
    manager = pywrapcp.RoutingIndexManager(len(matriz), 1, deposito)
    routing = pywrapcp.RoutingModel(manager)

    def callback_dist(from_idx, to_idx):
        return matriz[manager.IndexToNode(from_idx)][manager.IndexToNode(to_idx)]

    idx = routing.RegisterTransitCallback(callback_dist)
    routing.SetArcCostEvaluatorOfAllVehicles(idx)

    params = pywrapcp.DefaultRoutingSearchParameters()
    params.first_solution_strategy = routing_enums_pb2.FirstSolutionStrategy.PATH_CHEAPEST_ARC

    solucao = routing.SolveWithParameters(params)
    rota = []
    if solucao:
        index = routing.Start(0)
        while not routing.IsEnd(index):
            rota.append(manager.IndexToNode(index))
            index = solucao.Value(routing.NextVar(index))
        rota.append(manager.IndexToNode(index))
    return rota


def resolver_vrp(
    coords: Sequence[tuple[float, float]],
    num_veiculos: int,
    capacidades: Sequence[int],
    demandas: Sequence[int],
    deposito: int = 0,
) -> list[list[int]]:
    """
    VRP com restrições de capacidade. Retorna lista de rotas por veículo.
    """
    matriz = criar_matriz_distancias(coords)
    manager = pywrapcp.RoutingIndexManager(len(matriz), num_veiculos, deposito)
    routing = pywrapcp.RoutingModel(manager)

    def cb_dist(f, t):
        return matriz[manager.IndexToNode(f)][manager.IndexToNode(t)]

    def cb_dem(f):
        return demandas[manager.IndexToNode(f)]

    t_idx = routing.RegisterTransitCallback(cb_dist)
    routing.SetArcCostEvaluatorOfAllVehicles(t_idx)
    d_idx = routing.RegisterUnaryTransitCallback(cb_dem)
    routing.AddDimensionWithVehicleCapacity(d_idx, 0, capacidades, True, "Capacity")

    params = pywrapcp.DefaultRoutingSearchParameters()
    params.first_solution_strategy = routing_enums_pb2.FirstSolutionStrategy.PATH_CHEAPEST_ARC

    solucao = routing.SolveWithParameters(params)
    rotas = []
    if solucao:
        for v in range(num_veiculos):
            rota = []
            index = routing.Start(v)
            while not routing.IsEnd(index):
                rota.append(manager.IndexToNode(index))
                index = solucao.Value(routing.NextVar(index))
            rota.append(manager.IndexToNode(index))
            rotas.append(rota)
    return rotas
