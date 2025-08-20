import traceback

import pandas as pd
from sqlalchemy import create_engine, text
import json
import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[logging.StreamHandler()]
)
logger = logging.getLogger(__name__)

def create_database_if_not_exists(dbname, user, password, host, port):
    try:
        conn = psycopg2.connect(dbname="postgres", user=user, password=password, host=host, port=port)
        conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
        cursor = conn.cursor()
        cursor.execute(f"CREATE DATABASE {dbname}")
        logger.info(f"Created database {dbname}")
        cursor.close()
        conn.close()
    except psycopg2.Error as e:
        if "already exists" in str(e):
            logger.info(f"Database {dbname} already exists")
        else:
            logger.error(f"Failed to create database: {e}")
            raise

def get_postgres_type(dtype):
    dtype_mapping = {
        "int64": "INTEGER",
        "int32": "INTEGER",
        "float64": "DOUBLE PRECISION",
        "float32": "DOUBLE PRECISION",
        "object": "TEXT",
        "bool": "BOOLEAN",
        "datetime64[ns]": "TIMESTAMP"
    }
    return dtype_mapping.get(str(dtype), "TEXT")

def load_to_postgres(df: pd.DataFrame, table_name: str, config_path="C:/DataEngineer/Projects/etl_project/config/db_config.json"):
    if df.empty:
        logger.warning("No data to load.")
        return

    try:
        with open(config_path) as f:
            creds = json.load(f)

        create_database_if_not_exists(
            dbname=creds["dbname"],
            user=creds["user"],
            password=creds["password"],
            host=creds["host"],
            port=creds["port"]
        )

        connection_string = f"postgresql+psycopg2://{creds['user']}:{creds['password']}@{creds['host']}:{creds['port']}/{creds['dbname']}"
        engine = create_engine(connection_string)

        columns = [(col, get_postgres_type(dtype)) for col, dtype in df.dtypes.items()]
        column_definitions = ", ".join(f"{col} {pg_type}" for col, pg_type in columns)
        create_table_query = f"""
        CREATE TABLE {table_name} (
            {column_definitions}
        )
        """

        with engine.connect() as connection:
            with connection.begin():
                connection.execute(text(f"DROP TABLE IF EXISTS {table_name}"))
                connection.execute(text(create_table_query))
                logger.info(f"Created table {table_name}")

        with engine.connect() as connection:
            with connection.begin():
                insert_query = text(f"""
                INSERT INTO {table_name} ({', '.join(df.columns)})
                VALUES ({', '.join([':' + col for col in df.columns])})
                """)
                connection.execute(insert_query, [dict(row) for row in df.to_dict("records")])
                logger.info(f"Loaded {len(df)} rows into {table_name}")

    except Exception as e:
        logger.error(f"Failed to load into DB: {e}")
        traceback.print_exc()
    finally:
        engine.dispose()

