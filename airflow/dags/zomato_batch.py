from datetime import datetime

from airflow import DAG
from airflow.providers.common.sql.operators.sql import SQLExecuteQueryOperator
from airflow.providers.standard.operators.bash import BashOperator


DBT = "/opt/airflow/dbt_venv/bin/dbt"
DBT_PROJECT = "/opt/airflow/dbt/zomato"


COPY_RAW = [
    "USE WAREHOUSE ZOMATO_WH",

    """
    COPY INTO ZOMATO.RAW.RESTAURANTS
    FROM @ZOMATO.RAW.ZOMATO_RAW_STAGE
    FILES = ('restaurant.csv')
    FILE_FORMAT = (FORMAT_NAME = 'ZOMATO.RAW.CSV_FMT')
    ON_ERROR = 'CONTINUE'
    """,

    """
    COPY INTO ZOMATO.RAW.USERS
    FROM @ZOMATO.RAW.ZOMATO_RAW_STAGE
    FILES = ('users.csv')
    FILE_FORMAT = (FORMAT_NAME = 'ZOMATO.RAW.CSV_FMT')
    ON_ERROR = 'CONTINUE'
    """,

    """
    COPY INTO ZOMATO.RAW.FOOD
    FROM @ZOMATO.RAW.ZOMATO_RAW_STAGE
    FILES = ('food.csv')
    FILE_FORMAT = (FORMAT_NAME = 'ZOMATO.RAW.CSV_FMT')
    ON_ERROR = 'CONTINUE'
    """,

    """
    COPY INTO ZOMATO.RAW.MENU
    FROM @ZOMATO.RAW.ZOMATO_RAW_STAGE
    FILES = ('menu.csv')
    FILE_FORMAT = (FORMAT_NAME = 'ZOMATO.RAW.CSV_FMT')
    ON_ERROR = 'CONTINUE'
    """,

    """
    COPY INTO ZOMATO.RAW.ORDERS
    FROM @ZOMATO.RAW.ZOMATO_RAW_STAGE
    FILES = ('orders.csv')
    FILE_FORMAT = (FORMAT_NAME = 'ZOMATO.RAW.CSV_FMT')
    ON_ERROR = 'ABORT_STATEMENT'
    """,

    """
    COPY INTO ZOMATO.RAW.ORDER_ITEMS
    FROM @ZOMATO.RAW.ZOMATO_RAW_STAGE
    FILES = ('order_items.csv')
    FILE_FORMAT = (FORMAT_NAME = 'ZOMATO.RAW.CSV_FMT')
    ON_ERROR = 'ABORT_STATEMENT'
    """,

    """
    COPY INTO ZOMATO.RAW.REVIEWS
    FROM @ZOMATO.RAW.ZOMATO_RAW_STAGE
    FILES = ('reviews.csv')
    FILE_FORMAT = (FORMAT_NAME = 'ZOMATO.RAW.CSV_FMT')
    ON_ERROR = 'ABORT_STATEMENT'
    """
]


with DAG(
    dag_id="zomato_batch",
    start_date=datetime(2024, 1, 1),
    schedule="@daily",
    catchup=False,
    tags=["zomato", "dbt", "snowflake"],
    doc_md="Zomato end-to-end data pipeline using Airflow, Snowflake and dbt."
) as dag:

    # Step 1: Load raw CSV data into Snowflake

    reload_raw = SQLExecuteQueryOperator(
        task_id="reload_raw",
        conn_id="snowflake_default",
        sql=COPY_RAW,
        autocommit=True
    )

    # Step 2: Build core dbt models

    dbt_build_core = BashOperator(
        task_id="dbt_build_core",
        bash_command=(
            f"{DBT} build "
            f"--exclude tag:ai "
            f"--project-dir {DBT_PROJECT} "
            f"--profiles-dir {DBT_PROJECT}"
        )
    )

    # Step 3: Enrich reviews using AI

    enrich_reviews = BashOperator(
        task_id="enrich_reviews",
        bash_command="python /opt/airflow/ai/enrich_reviews.py"
    )

    # Step 4: Build AI dbt models

    dbt_build_ai = BashOperator(
        task_id="dbt_build_ai",
        bash_command=(
            f"{DBT} build "
            f"--select tag:ai "
            f"--project-dir {DBT_PROJECT} "
            f"--profiles-dir {DBT_PROJECT}"
        )
    )

    # Pipeline dependencies

    reload_raw >> dbt_build_core >> enrich_reviews >> dbt_build_ai