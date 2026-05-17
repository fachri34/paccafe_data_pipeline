import pandas as pd
from datetime import datetime
from src.helper.connection import db_connection
import os
from dotenv import load_dotenv
from src.log.log import etl_log, read_etl_log
import sqlalchemy

load_dotenv(".env")

STG_POSTGRES_DB= os.getenv("STG_POSTGRES_DB")
STG_POSTGRES_HOST= os.getenv("STG_POSTGRES_HOST")
STG_POSTGRES_USER= os.getenv("STG_POSTGRES_USER")
STG_POSTGRES_PASSWORD= os.getenv("STG_POSTGRES_PASSWORD")
STG_POSTGRES_PORT = os.getenv("STG_POSTGRES_PORT")
def extract_staging(table_name: str):

    log_msg = {}

    try:

        staging_connection = db_connection(
            STG_POSTGRES_USER,
            STG_POSTGRES_PASSWORD,
            STG_POSTGRES_HOST,
            STG_POSTGRES_PORT,
            STG_POSTGRES_DB
        )


        filter_log = {
            "step_name": "warehouse",
            "table_name": table_name,
            "status": "success",
            "process": "load"
        }

        etl_log_df = read_etl_log(filter_log)

        if etl_log_df.empty or etl_log_df["max"][0] is None:
            etl_date = "1111-01-01"
        else:
            etl_date = etl_log_df["max"][0]

        query = sqlalchemy.text(f"""
            SELECT *
            FROM staging.{table_name}
            WHERE created_at > :etl_date
        """)

        df = pd.read_sql(
            sql=query,
            con=staging_connection,
            params={"etl_date": etl_date}
        )


        log_msg = {
            "step": "warehouse",
            "process": "extraction",
            "status": "success",
            "source": "staging",
            "table_name": table_name,
            "etl_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

        return df

    except Exception as e:

        log_msg = {
            "step": "warehouse",
            "process": "extraction",
            "status": "failed",
            "source": "staging",
            "table_name": table_name,
            "etl_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "error_msg": str(e)
        }

        print(f"ERROR extract_staging {table_name}: {e}")

        raise e

    finally:
        if log_msg:
            etl_log(log_msg)