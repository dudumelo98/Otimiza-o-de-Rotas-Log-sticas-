from fastapi.testclient import TestClient

from api import app

client = TestClient(app)


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


def test_tsp_smoke():
    payload = {
        "entregas": [
            {"id": "depot", "lat": -23.561414, "lon": -46.656059, "demanda": 0},
            {"id": "e01", "lat": -23.5679, "lon": -46.6904, "demanda": 1},
            {"id": "e02", "lat": -23.5889, "lon": -46.6389, "demanda": 1},
        ],
        "deposito_idx": 0,
    }
    r = client.post("/otimizar/tsp", json=payload)
    assert r.status_code == 200
    data = r.json()
    assert "rota" in data
    assert data["rota"][0] == "depot"
    assert data["rota"][-1] == "depot"


def test_vrp_smoke():
    payload = {
        "entregas": [
            {"id": "depot", "lat": -23.561414, "lon": -46.656059, "demanda": 0},
            {"id": "e01", "lat": -23.5679, "lon": -46.6904, "demanda": 2},
            {"id": "e02", "lat": -23.5889, "lon": -46.6389, "demanda": 1},
            {"id": "e03", "lat": -23.5489, "lon": -46.5928, "demanda": 1},
        ],
        "num_veiculos": 2,
        "capacidades": [3, 3],
        "deposito_idx": 0,
    }
    r = client.post("/otimizar/vrp", json=payload)
    assert r.status_code == 200
    data = r.json()
    assert "rotas" in data
    assert len(data["rotas"]) == 2


def test_clusterizar_kmeans_smoke():
    payload = {
        "entregas": [
            {"id": "a", "lat": -23.561414, "lon": -46.656059, "demanda": 1},
            {"id": "b", "lat": -23.5679, "lon": -46.6904, "demanda": 1},
            {"id": "c", "lat": -23.5889, "lon": -46.6389, "demanda": 1},
            {"id": "d", "lat": -23.5489, "lon": -46.5928, "demanda": 1},
        ],
        "n_clusters": 2,
        "metodo": "kmeans",
    }
    r = client.post("/clusterizar", json=payload)
    assert r.status_code == 200
    data = r.json()
    assert "entregas" in data and "metricas" in data
    assert "silhouette" in data["metricas"]


def test_clusterizar_kmeans_rejects_too_many_clusters():
    payload = {
        "entregas": [
            {"id": "a", "lat": -23.561414, "lon": -46.656059, "demanda": 1},
            {"id": "b", "lat": -23.5679, "lon": -46.6904, "demanda": 1},
        ],
        "n_clusters": 10,
        "metodo": "kmeans",
    }
    r = client.post("/clusterizar", json=payload)
    assert r.status_code == 400
