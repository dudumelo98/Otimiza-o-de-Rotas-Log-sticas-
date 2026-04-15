"""
Vou centralizar aqui toda a lógica de ingestão e limpeza de dados.
Duas fontes principais: LPI do Banco Mundial e SIDRA do IBGE.
"""

import pandas as pd


def carregar_lpi(caminho: str = "data/raw/lpi_example.csv") -> pd.DataFrame:
    """
    Carrego o Logistics Performance Index do Banco Mundial.
    Download: https://lpi.worldbank.org/
    """
    df = pd.read_csv(caminho)
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
    return df


def carregar_sidra(caminho: str = "data/raw/sidra_transporte.csv") -> pd.DataFrame:
    """
    Carrego os dados de transporte rodoviário do IBGE via SIDRA.
    Fonte: https://sidra.ibge.gov.br/
    """
    df = pd.read_csv(caminho, skiprows=3, encoding="latin1")
    df = df.dropna(how="all")
    return df


def limpar_dados_entregas(df: pd.DataFrame) -> pd.DataFrame:
    """
    Limpeza básica antes de qualquer modelagem:
    removo duplicatas, trato nulos e padronizo coordenadas.
    """
    df = df.drop_duplicates()
    df = df.dropna(subset=["lat", "lon", "endereco"])
    df["lat"] = pd.to_numeric(df["lat"], errors="coerce")
    df["lon"] = pd.to_numeric(df["lon"], errors="coerce")
    df = df.dropna(subset=["lat", "lon"])
    return df
