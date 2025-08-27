# Instacart ETL Project
## Overview

This project demonstrates a modular ETL workflow using Python, Pandas, and PostgreSQL. It leverages the Instacart Market Basket Analysis dataset from Kaggle to practice:

Python OOP for ETL pipelines

Data loading, transformation, and aggregation

Writing SQL queries including joins, subqueries, and window functions

Storing processed data in PostgreSQL

The architecture separates concerns into:

DataLoader (loader.py) — handles CSV ingestion

Base Pipeline (base.py) — abstract class defining extract → transform → load

Pipeline subclasses (pipelines/) — perform specific transformations

Run script (run.py) — orchestrates all pipelines and writes to Postgres

## Project Structure
instacart_etl/
│── venv/                     # Virtual environment (ignored in git)
│── data/                     # Raw/downloaded CSVs (ignored in git)
│── etl/
│   ├── __init__.py
│   ├── base.py               # Base pipeline class
│   ├── loader.py             # DataLoader for CSV ingestion
│   └── pipelines/
│       ├── __init__.py
│       ├── top_products.py
│       └── reorder_rate.py
│── run.py                    # Orchestrator script
│── download_data.py          # Script to download Instacart dataset from Kaggle
│── .env                      # Environment variables for credentials (ignored in git)
│── requirements.txt          # Python dependencies
│── README.md

## Getting Started
### 1. Clone the repo
git clone <repo-url>
cd instacart_etl

### 2. Create a virtual environment
python3 -m venv venv
source venv/bin/activate   # Linux/Mac
or
venv\Scripts\activate      # Windows

### 3. Install dependencies
python -m pip install --upgrade pip
python -m pip install -r requirements.txt


The requirements.txt includes:

#### ETL and data processing
pandas>=2.0.0
numpy>=1.25.0

#### Database connectivity
SQLAlchemy>=2.0.0
psycopg2-binary>=2.9.0

#### Kaggle API
kaggle>=1.5.16
python-dotenv>=1.0.0

#### Optional: progress bars
tqdm>=4.66.0

### 4. Set up environment variables

Create a .env file at the project root:

KAGGLE_USERNAME=your_kaggle_username
KAGGLE_KEY=your_kaggle_api_key
DB_USER=your_postgres_user
DB_PASS=your_postgres_password
DB_HOST=localhost
DB_NAME=instacart


Important: Do not commit .env to git.

### 5. Download the data
python download_data.py


This will download the Instacart CSV files into data/ and unzip them.

### 6. Run the ETL pipelines
python run.py


This script will:

Load CSVs via DataLoader

Run pipeline transformations

Load results into PostgreSQL tables

## SQL Analysis

#### After running the pipelines, data is stored in Postgres tables such as:

top_products

reorder_rate

## Best Practices Followed

No raw data or credentials in GitHub — data/ and .env are gitignored.

Modular OOP design — pipelines are reusable and extendable.

Environment variables for secrets and Postgres connection.

Kaggle dataset downloaded on demand.

## Next Steps / Extensions

Implement additional pipelines (e.g., aisle popularity, reorder patterns).

Expand SQL scripts to include more window functions, CTEs, and analytical queries.

Optionally integrate automated testing for pipeline outputs.

Containerize the ETL workflow using Docker for reproducibility.