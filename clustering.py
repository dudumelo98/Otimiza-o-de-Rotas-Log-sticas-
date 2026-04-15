"""
Antes de otimizar rotas, preciso agrupar as entregas geograficamente.
Isso reduz o espaço de busca e melhora a qualidade das soluções finais.
"""

from typing import Any

import numpy as np
import pandas as pd
from sklearn.cluster import DBSCAN, KMeans
from sklearn.metrics import silhouette_score


def clusterizar_entregas(
    df: pd.DataFrame,
    n_clusters: int = 5,
    metodo: str = "kmeans",
    verbose: bool = True,
) -> tuple[pd.DataFrame, dict[str, Any]]:
    coords = df[["lat", "lon"]].values
    info: dict[str, Any] = {}

    if metodo == "kmeans":
        modelo = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
        df = df.copy()
        df["cluster"] = modelo.fit_predict(coords)
        score = float(silhouette_score(coords, df["cluster"]))
        info["silhouette"] = score
        if verbose:
            print(f"Silhouette Score (KMeans, k={n_clusters}): {score:.3f}")

    elif metodo == "dbscan":
        modelo = DBSCAN(eps=0.01, min_samples=3)
        df = df.copy()
        df["cluster"] = modelo.fit_predict(coords)
        n_encontrados = len(set(df["cluster"])) - (1 if -1 in df["cluster"].values else 0)
        info["n_clusters"] = n_encontrados
        if verbose:
            print(f"DBSCAN encontrou {n_encontrados} clusters")

    else:
        raise ValueError(f"Método desconhecido: {metodo!r}. Use 'kmeans' ou 'dbscan'.")

    return df, info


def escolher_k_otimo(df: pd.DataFrame, k_max: int = 10) -> int:
    """
    Método do cotovelo para escolher o número ideal de clusters.
    """
    coords = df[["lat", "lon"]].values
    inercias = []
    for k in range(2, k_max + 1):
        modelo = KMeans(n_clusters=k, random_state=42, n_init=10)
        modelo.fit(coords)
        inercias.append(modelo.inertia_)
    deltas = np.diff(inercias)
    k_otimo = int(np.argmin(deltas)) + 2
    return k_otimo
