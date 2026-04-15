from routing import resolver_tsp, resolver_vrp


def test_resolver_tsp_returns_cycle():
    coords = [
        (-23.561414, -46.656059),
        (-23.5679, -46.6904),
        (-23.5889, -46.6389),
    ]
    rota = resolver_tsp(coords, deposito=0)
    assert rota[0] == 0
    assert rota[-1] == 0
    assert set(rota[:-1]) == {0, 1, 2}


def test_resolver_vrp_returns_one_route_per_vehicle():
    coords = [
        (-23.561414, -46.656059),
        (-23.5679, -46.6904),
        (-23.5889, -46.6389),
        (-23.5489, -46.5928),
    ]
    demandas = [0, 2, 1, 1]
    rotas = resolver_vrp(coords, num_veiculos=2, capacidades=[3, 3], demandas=demandas, deposito=0)
    assert len(rotas) == 2
    for r in rotas:
        assert r[0] == 0
        assert r[-1] == 0
