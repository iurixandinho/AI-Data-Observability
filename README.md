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
