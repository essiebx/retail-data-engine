# Retail Data Engine

## Project Overview

The Retail Data Engine is a robust data engineering pipeline designed to automate the extraction, loading, and transformation of retail product data. It fetches data from an external API, lands it in a Snowflake data warehouse, and uses dbt (data build tool) for relational transformations.

---

## Project Documentation

Detailed project requirements and specifications can be found in the [Product Requirements Document (PRD)](PRD.md).

---

## Technical Documentation

### Project Structure
- `scripts/`: Contains Python scripts for data ingestion.
- `models/dbt_retail/`: The dbt project root containing models, configurations, and sources.
- `airflow/`: Contains Airflow DAG definitions for orchestration.
- `data/`: Temporary local storage for data files before cloud upload.

### Data Ingestion
The ingestion process is handled by `scripts/extract_products.py`.
1. **API Interaction:** Uses the `requests` library to fetch JSON data.
2. **Local Staging:** Stores the JSON locally in `data/products_raw.json`.
3. **Snowflake Integration:**
   - Connects using credentials from `.env`.
   - Ensures `RETAIL_STAGE` and `RAW_PRODUCTS` table exist.
   - Executes a `PUT` command to move data to the cloud stage.
   - Executes a `COPY INTO` command with `STRIP_OUTER_ARRAY=TRUE` to normalize the JSON entries.

### Data Transformation (dbt)
Located at `models/dbt_retail/`.
- **Source:** Defined in `models/src_retail.yml`, pointing to the `RETAILL_DB.RAW.RAW_PRODUCTS` table.
- **Models:**
  - `bronze`: Models that perform initial parsing and typing.
  - `silver`: Models that implement business logic or further cleaning.
- **Configuration:** Materialization is set to `table` globally in `dbt_project.yml`.

### Orchestration (Airflow)
The `airflow/dags/retail_dag.py` file defines a daily schedule for the ingestion script. It adds the project root to the system path to allow importing the Python extraction logic directly.

---

## Setup and Installation

### 1. Prerequisites
- Python 3.13+
- Snowflake Account
- Airflow Environment (optional for local testing)

### 2. Environment Configuration
Create a `.env` file in the project root with the following variables:
```env
SNOWFLAKE_ACCOUNT=your_account_identifier
SNOWFLAKE_USER=your_username
SNOWFLAKE_PASSWORD=your_password
SNOWFLAKE_WAREHOUSE=your_warehouse_name
SNOWFLAKE_DATABASE=your_database_name
SNOWFLAKE_SCHEMA=your_schema_name
```

### 3. Installation
```bash
# Clone the repository and navigate to the root
cd retail_data_engine

# Install dependencies within the virtual environment
source venv/bin/activate
pip install -r requirements.txt
```

---

## Usage Instructions

### Run Ingestion
To manually trigger the data pipeline from the API to Snowflake:
```bash
python3 scripts/extract_products.py
```

### Run Transformations
To run the dbt models:
```bash
cd models/dbt_retail
dbt run
```

### Serve Documentation
To view the dbt-generated documentation:
```bash
cd models/dbt_retail
dbt docs generate
dbt docs serve
```
