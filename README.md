# AI Data Observability

Independent portfolio demonstration of data engineering, financial data quality and machine learning. All observations are generated from a fixed random seed; no company data, infrastructure or credentials are required.

## English

Features: Streamlit overview, integer-cent financial reconciliation, Isolation Forest anomaly detection, a deterministic insight assistant, optional SQLite persistence and a simulated role-based access policy. The role selector is not authentication. The assistant is rule-based, not a generative AI integration. No production readiness or measured business impact is claimed.

## Português

Demonstração independente de engenharia de dados, qualidade financeira e aprendizado de máquina. Inclui painel Streamlit, conciliação em centavos inteiros, detecção de anomalias por Isolation Forest, assistente explicativo baseado em regras, persistência SQLite opcional e política de acesso simulada. Não possui autenticação real nem integração com LLM. Todos os dados são fictícios. Não utiliza servidores corporativos.

## Run / Executar (Python 3.11–3.14, subject to dependency availability)

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -m streamlit run app.py --server.address 127.0.0.1 --server.port 8511
```

Open / Abra: http://127.0.0.1:8511

## Architecture / Arquitetura

Synthetic generator → pandas → financial audit / Isolation Forest → Streamlit. SQLite persistence is an optional library component tested independently. No scheduler or external database is required.

## Limitations / Limitações

The model flags unusual synthetic observations; no labeled dataset or predictive performance validation is provided. Monetary mismatches are not proven losses. The demo is not a secure multi-user service. Production deployment would require real authentication, secrets management, access controls, operational monitoring and validation.

## Roadmap

Predictive evaluation, optional local LLM, real authentication, scheduled ingestion and deployment automation are future extensions, not implemented features.

## Version 1.1 - Professional Interface

### New Features

- Professional dark theme and redesigned sidebar.
- Executive dashboard with four key performance indicators.
- Interactive Altair charts.
- Pipeline and date range filters.
- Financial reconciliation and mismatch rate.
- CSV export of financial discrepancies.
- Visual anomaly detection using Isolation Forest.
- Enhanced rule-based insight assistant.
- Simulated Analyst and Viewer access profiles.
- Responsive dashboard layout.

### Validation

- 12 automated regression tests passed locally.
- Four dashboard modules visually validated.
- Pipeline and date range filters validated.
- Financial audit CSV export validated.
- Simulated access policies validated.
- Dependency consistency verified with pip check.

### Melhorias da versao 1.1

- Interface profissional com tema escuro.
- Indicadores executivos e graficos interativos.
- Filtros por periodo e pipeline.
- Exportacao da auditoria financeira em CSV.
- Visualizacao aprimorada das anomalias.
- Controle demonstrativo de perfis de acesso.

### Technical Stack

Python | Pandas | Scikit-learn | Streamlit | Altair | SQLite | GitHub Actions

### Important Notice

This project uses synthetic data exclusively.
Anomaly detection is not a measure of predictive accuracy.
Access profiles are simulated, not real authentication.
The insight assistant is rule-based, not an LLM.
This application is a portfolio demonstration, not a production service.

## Version 1.2 - Advanced Executive Dashboard

- Financial Data Quality Score.
- Pipeline Health Score.
- Configurable SLA latency threshold.
- Pipeline performance ranking.
- Historical performance trends.
- Financial severity classification.
- CSV severity report export.
- Deterministic executive summary.
- 32 automated tests passed locally.

All data is synthetic. SLA thresholds, severity levels
and health score weights are demonstrative.
