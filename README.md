# Instacart ETL Project
## Overview

This project is a learning-focused ETL pipeline built around the Instacart Market Basket Analysis dataset.
The goal is to:

Practice Python fundamentals (functions, classes, exceptions, pandas).

Refresh SQL skills (joins, subqueries, window functions).

Design modular ETL pipelines with OOP principles.

Load processed data into Postgres for SQL querying.

## Project Structure
instacart_etl/

│── pipelines/               # Reusable ETL pipelines (OOP-based)

│   ├── base.py               # Base Pipeline class

│   ├── top_selling.py        # Example: Top selling products

│

│── loader.py                 # Handles dataset loading

│── run.py                    # Executes pipelines

│── download_data.py          # Downloads raw Kaggle dataset

│

│── .env                      # Stores Postgres & Kaggle credentials (not committed)

│── requirements.txt          # Dependencies

│── README.md                 # Documentation

## Setup

### Clone repository

git clone https://github.com/<your-username>/Instacart-ETL-Project.git
cd Instacart-ETL-Project


### Create & activate virtual environment

python3 -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows


### Install dependencies

pip install -r requirements.txt


### Set environment variables in .env:

KAGGLE_USERNAME=your_username
KAGGLE_KEY=your_key
POSTGRES_USER=your_user
POSTGRES_PASSWORD=your_password
POSTGRES_DB=instacart
POSTGRES_HOST=localhost
POSTGRES_PORT=5432


### Download dataset

python download_data.py


### Run a pipeline

python run.py --pipeline TopSellingProductsPipeline

## Roadmap
### Phase 1 (Current Project — Focused & Core)

Python-based ETL pipelines with OOP

Data ingestion via Kaggle API

Transformations with pandas

Load results into Postgres

Write and run SQL queries (joins, window functions, etc.)

### Phase 2 (Fork: “Instacart ETL Extended”)

When the core project is solid, a new repo can extend this stack with:

Containerization → Docker for reproducibility

Orchestration → Airflow / Mage / Prefect to schedule and monitor pipelines

Infrastructure as Code → Terraform to provision Postgres, storage, orchestration tools

Transformations → dbt for SQL-first modeling

Data Quality → Great Expectations for validation

Monitoring → Prometheus + Grafana for observability

## Key Learning Goals

Write clean, reusable pipelines using OOP.

Manage environment variables and secrets securely with .env.

Practice real SQL queries against processed tables.

Understand how a small project could evolve into a production-grade data stack.