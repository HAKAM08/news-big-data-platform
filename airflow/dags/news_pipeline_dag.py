from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime


# =========================================
# DEFAULT CONFIG
# =========================================

default_args = {

    "owner": "hamza",

    "depends_on_past": False,

    "start_date": datetime(2026, 5, 11),

    "retries": 1
}


# =========================================
# DAG
# =========================================

with DAG(

    dag_id="news_big_data_pipeline",

    default_args=default_args,

    schedule_interval="@daily",

    catchup=False,

    description="Big Data News Pipeline"

) as dag:


    # =========================================
    # MULTI-SOURCE SCRAPING
    # =========================================

    scrape_task = BashOperator(

        task_id="scrape_news",

        bash_command=(
            "cd /opt/airflow/project && "
            "python scraper/main.py"
        )
    )


    # =========================================
    # SILVER ETL
    # =========================================

    silver_task = BashOperator(

        task_id="silver_etl",

        bash_command=(
            "cd /opt/airflow/project && "
            "python etl/silver_transform.py"
        )
    )


    # =========================================
    # GOLD ETL
    # =========================================

    gold_task = BashOperator(

        task_id="gold_etl",

        bash_command=(
            "cd /opt/airflow/project && "
            "python etl/gold_transform.py"
        )
    )


    # =========================================
    # POSTGRES LOAD
    # =========================================

    postgres_task = BashOperator(

        task_id="load_postgres",

        bash_command=(
            "cd /opt/airflow/project && "
            "python warehouse/load_gold_to_postgres.py"
        )
    )


    # =========================================
    # PIPELINE ORDER
    # =========================================

    scrape_task >> silver_task >> gold_task >> postgres_task