from airflow.models import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime

import sys
import os
BASE_DIR = "C:\DataEngineer\Projects"
sys.path.insert(0, os.path.join(BASE_DIR, "scripts"))

from etl_project.scripts.main_etl import main

with DAG(
    dag_id="etl_pipeline",
    start_date=datetime(2025, 8, 20),
    schedule_interval="@daily",
    catchup=False
) as dag:

    run_etl = PythonOperator(
        task_id="run_full_etl",
        python_callable=main
    )
