from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
import sys
import os

# Add the project root to path so we can import modules
project_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if project_root not in sys.path:
    sys.path.append(project_root)

from scripts.extract_products import ingest_retail_data

default_args = {
    'owner': 'retail_eng',
    'depends_on_past': False,
    'start_date': datetime(2024, 1, 1),
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

with DAG(
    'retail_ingestion_pipeline',
    default_args=default_args,
    description='Pipeline to fetch retail data and load into Snowflake',
    schedule_interval=timedelta(days=1),
    catchup=False,
) as dag:

    extract_load_task = PythonOperator(
        task_id='extract_and_load_to_snowflake',
        python_callable=ingest_retail_data,
    )

    extract_load_task
