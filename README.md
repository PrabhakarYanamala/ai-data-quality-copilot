# AI Data Quality Copilot

An AI-assisted data quality platform for modern data engineering pipelines. It profiles datasets, detects anomalies, generates data-quality checks with an LLM, and produces a plain-English quality report — the kind of tool a data platform team uses before data reaches analytics and ML consumers.

## Why this project
Data engineers spend hours writing repetitive validation rules. This project combines classic data engineering (profiling, schema checks, anomaly detection) with Gen AI (LLM-generated checks and explanations) to automate that work while keeping a human in control of the final rules.

## Features
- **Dataset profiling** — row counts, null rates, cardinality, numeric distributions, schema inference
- **Anomaly detection** — statistical outliers (z-score / IQR), volume drops, freshness checks
- **AI check generation** — an LLM proposes Great Expectations-style validation rules from the profile
- **AI explanations** — failed checks are explained in plain English with suggested fixes
- **Pipeline-ready** — runs as a CLI or a scheduled job; designed to sit after Databricks / Airflow ingestion
- **Sample data included** — run it end-to-end with no setup

## Tech stack
Python · pandas · SQL · OpenAI API (optional, falls back to rule-based mode) · pytest · GitHub Actions

## Quick start
```bash
pip install -r requirements.txt
python -m src.main data/sample_orders.csv
```

## Roadmap
- [ ] Databricks / Delta Lake connector
- [ ] Snowflake connector
- [ ] Airflow operator
- [ ] Slack / email alerting on failed checks
- [ ] Streamlit dashboard

## Author
Prabhakar Yanamala — Senior Data Engineer (Databricks · PySpark · Airflow · Snowflake · Azure & AWS · Kafka)
