<<<<<<< HEAD
# Otimiza-o-de-Rotas-Log-sticas-
# Otimização de Rotas Logísticas com IA (FastAPI + OR-Tools)  Uma transportadora que desperdiça combustível não tem só um problema de custo — tem um problema de sobrevivência.  Rotas mal planejadas, frota subutilizada e entregas fora do prazo corroem a margem ao mesmo tempo. 
=======
# Otimização de Rotas Logísticas com IA (FastAPI + OR-Tools)

Uma transportadora que desperdiça combustível não tem só um problema de custo — tem um problema de sobrevivência.

Rotas mal planejadas, frota subutilizada e entregas fora do prazo corroem a margem ao mesmo tempo. Este projeto nasceu exatamente dessa dor: **transformar dados de entregas em decisões automáticas** (agrupar por região e calcular rotas melhores).

O “pulo do gato” aqui não é um algoritmo mágico: é a **combinação correta de técnicas conhecidas**, com uma API pronta para integração:

- **Clusterização geográfica** para dividir a operação em regiões (reduz o espaço de busca)
- **Otimização de rotas** com OR-Tools: **TSP** (1 veículo) e **VRP** (frota + capacidade)

## Por que isso importa (negócio)

Você envia um conjunto de entregas (lat/lon + demanda) e recebe:

- **Clusters** para dividir a operação por região
- **Rotas** otimizadas (TSP) ou por frota (VRP com capacidade)

**Nota importante**: o custo atual é **Haversine (metros, “linha reta”)** — ótimo para prototipagem. No roadmap está a evolução para **malha viária real (OSRM/Google Maps)**.

## O problema (em 30s)

- **Custo**: mais km rodado do que o necessário = combustível e manutenção mais caros
- **Prazo**: rotas ruins aumentam atraso e reentrega
- **Capacidade**: alocação errada de carga gera mais viagens e ociosidade

## Para quem

- Transportadoras e operadores logísticos
- E-commerce / last-mile / delivery
- Operações públicas com roteamento (coleta, saúde, serviços)

## Impacto esperado (o que você mede)

- **Custo por km**: redução quando a rota fica mais curta/eficiente
- **Entregas/dia**: aumento quando o tempo total de rota diminui
- **Pontualidade**: melhora ao reduzir desvios e retrabalho

## Status

- Projeto funcional (API + testes + CI + Docker)
- Próximo salto: custos de rua (OSRM) + janelas de tempo no VRP

## O que está implementado hoje

| Módulo | Função |
|--------|--------|
| `api.py` | `POST /otimizar/tsp`, `POST /otimizar/vrp`, `POST /clusterizar`, `GET /health` |
| `routing.py` | TSP e VRP (capacidade) com OR-Tools; matriz de custos = distância Haversine |
| `clustering.py` | K-Means e DBSCAN (scikit-learn), escolha de *k* por inércia |
| `data_loader.py` | Leitura de CSV (LPI, SIDRA) e limpeza de tabela de entregas |

## Estrutura do repositório

```
projeto4/
├── api.py
├── routing.py
├── clustering.py
├── data_loader.py
├── requirements.txt
├── requirements-dev.txt
├── Dockerfile
├── docker-compose.yml
├── pyproject.toml
├── tests/
├── README.md
└── data/
    └── raw/
        ├── sample_entregas.csv   # exemplo para testar limpeza / pipelines
        └── lpi_example.csv       # exemplo mínimo para carregar_lpi
```

## Requisitos

- Python 3.11+

## Instalação e execução

```bash
cd projeto4
pip install -r requirements.txt
python api.py
```

A API sobe em `http://127.0.0.1:8000`. Documentação interativa: `http://127.0.0.1:8000/docs`.

### Exemplo rápido (TSP) via curl

Corpo JSON (depósito = primeiro ponto, `deposito_idx=0`):

```json
{
  "entregas": [
    {"id": "depot", "lat": -23.55, "lon": -46.63, "demanda": 0},
    {"id": "a", "lat": -23.56, "lon": -46.64, "demanda": 1},
    {"id": "b", "lat": -23.54, "lon": -46.62, "demanda": 1}
  ],
  "deposito_idx": 0
}
```

Envie para `POST /otimizar/tsp`:

```bash
curl -X POST "http://127.0.0.1:8000/otimizar/tsp" ^
  -H "Content-Type: application/json" ^
  -d "{\"entregas\":[{\"id\":\"depot\",\"lat\":-23.55,\"lon\":-46.63,\"demanda\":0},{\"id\":\"a\",\"lat\":-23.56,\"lon\":-46.64,\"demanda\":1},{\"id\":\"b\",\"lat\":-23.54,\"lon\":-46.62,\"demanda\":1}],\"deposito_idx\":0}"
```

## Qualidade de engenharia (o que recrutador vê)

- **Testes**: `pytest` (API + rotas)
- **Lint/format**: `ruff` + `black`
- **Pre-commit**: hooks para manter padrão
- **Docker**: container pronto para executar
- **CI**: GitHub Actions rodando lint + testes

### Rodando testes e lint

```bash
pip install -r requirements.txt -r requirements-dev.txt
ruff check .
black --check .
pytest
```

### Rodando com Docker

```bash
docker compose up --build
```

## Contexto de negócio (visão)

Transportadoras e operações com frota perdem margem com rotas mal planejadas. Este projeto é um **núcleo técnico** para experimentar agrupamento regional + ordem de visitas otimizada; evoluções como malha viária (OSRM), janelas de tempo e integração ERP entram como próximos passos abaixo.

## Roadmap (não implementado no código atual)

- **OSRM / Google Maps**: custos reais de rua em tempo ou distância
- **VRP com janelas de tempo** (entregas com horários)
- **NetworkX**: análise de grafos auxiliar
- **Notebooks** (EDA, RL, etc.) e **PySpark** para volume muito grande
- **Algoritmos genéticos** e **reinforcement learning** para cenários dinâmicos
- **Power BI** ou outro BI para indicadores operacionais

## Fontes de dados (opcional)

- [Logistics Performance Index (Banco Mundial)](https://lpi.worldbank.org/)
- [SIDRA — IBGE](https://sidra.ibge.gov.br/) (formato do CSV do SIDRA pode exigir ajuste em `carregar_sidra`)

## Licença

MIT
>>>>>>> 5a75e07 (feat: API de otimização de rotas (TSP/VRP) com CI, Docker e testes)
