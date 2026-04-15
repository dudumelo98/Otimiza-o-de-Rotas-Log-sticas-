"""
API REST para integração com ERP e rastreamento de frota.
"""

from typing import Any, Literal

import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from clustering import clusterizar_entregas
from routing import resolver_tsp, resolver_vrp

app = FastAPI(title="Otimização de Rotas Logísticas", version="1.0.0")


class Entrega(BaseModel):
    id: str
    lat: float
    lon: float
    demanda: int | None = 1


class ReqTSP(BaseModel):
    entregas: list[Entrega]
    deposito_idx: int = 0


class ReqVRP(BaseModel):
    entregas: list[Entrega]
    num_veiculos: int
    capacidades: list[int]
    deposito_idx: int = 0


class ReqCluster(BaseModel):
    entregas: list[Entrega]
    n_clusters: int = Field(default=5, ge=2, le=50)
    metodo: Literal["kmeans", "dbscan"] = "kmeans"


@app.post("/otimizar/tsp")
def otimizar_tsp(req: ReqTSP):
    coords = [(e.lat, e.lon) for e in req.entregas]
    rota = resolver_tsp(coords, deposito=req.deposito_idx)
    return {"rota": [req.entregas[i].id for i in rota], "total_paradas": len(rota)}


@app.post("/otimizar/vrp")
def otimizar_vrp(req: ReqVRP):
    coords = [(e.lat, e.lon) for e in req.entregas]
    demandas = [e.demanda for e in req.entregas]
    rotas = resolver_vrp(coords, req.num_veiculos, req.capacidades, demandas, req.deposito_idx)
    return {
        "rotas": [
            {"veiculo": i + 1, "rota": [req.entregas[j].id for j in r]} for i, r in enumerate(rotas)
        ]
    }


@app.post("/clusterizar")
def clusterizar(req: ReqCluster) -> dict[str, Any]:
    if req.metodo == "kmeans" and req.n_clusters > len(req.entregas):
        raise HTTPException(
            status_code=400,
            detail="n_clusters não pode ser maior que o número de entregas.",
        )
    df = pd.DataFrame([e.model_dump() for e in req.entregas])
    df_out, metricas = clusterizar_entregas(
        df,
        n_clusters=req.n_clusters,
        metodo=req.metodo,
        verbose=False,
    )
    entregas = df_out[["id", "lat", "lon", "cluster"]].to_dict(orient="records")
    return {"entregas": entregas, "metricas": metricas}


@app.get("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("api:app", host="127.0.0.1", port=8000, reload=True)
