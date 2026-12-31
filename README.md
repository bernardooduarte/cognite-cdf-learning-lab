# Cognite CDF Learning Lab

Exemplos de estudo com o SDK Python da Cognite: autenticação, criação de ativos e séries temporais, ingestão e consulta. Os dados são fictícios.

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt pytest
python -m pytest            # usa o cliente simulado do SDK, sem conta na Cognite
```

Para rodar num projeto do Cognite Data Fusion, copie `.env.example` para `.env`, preencha e execute, nesta ordem:

```bash
python -m examples.data_integration.create_assets
python -m examples.data_integration.create_timeseries
python -m examples.data_integration.ingest_datapoints
python -m examples.data_retrieval.retrieve_timeseries
```

Os exemplos de criação gravam no projeto configurado. `contextualization`, `extractor_utils` e `transformations` ainda estão vazios.
