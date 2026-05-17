import pandas as pd
from datetime import datetime
from src.log.log import etl_log, read_etl_log
from src.helper.connection import db_connection, extract_sheet
from src.helper.read_sql import read_sql
import os
from dotenv import load_dotenv
import sqlalchemy

load_dotenv(".env")

SRC_POSTGRES_DB = os.getenv("SRC_POSTGRES_DB")
SRC_POSTGRES_HOST = os.getenv("SRC_POSTGRES_HOST")
SRC_POSTGRES_USER = os.getenv("SRC_POSTGRES_USER")
SRC_POSTGRES_PASSWORD = os.getenv("SRC_POSTGRES_PASSWORD")
SRC_POSTGRES_PORT = os.getenv("SRC_POSTGRES_PORT")
def extract_database(table_name: str):

    log_msg = {}

    try:
        source_connection = db_connection(
            SRC_POSTGRES_USER,
            SRC_POSTGRES_PASSWORD,
            SRC_POSTGRES_HOST,
            SRC_POSTGRES_PORT,
            SRC_POSTGRES_DB
        )

        filter_log = {
            "step_name": "staging",
            "table_name": table_name,
            "status": "success",
            "process": "load"
        }

        etl_log_df = read_etl_log(filter_log)

        # initial load
        if etl_log_df.empty or etl_log_df["max"][0] is None:
            etl_date = "1111-01-01"
        else:
            etl_date = etl_log_df["max"][0]

        query = sqlalchemy.text(read_sql(table_name))

        df = pd.read_sql(
            sql=query,
            con=source_connection,
            params={"etl_date": etl_date}
        )

        log_msg = {
            "step": "staging",
            "process": "extraction",
            "status": "success",
            "source": "database",
            "table_name": table_name,
            "etl_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

        return df

    except Exception as e:

        log_msg = {
            "step": "staging",
            "process": "extraction",
            "status": "failed",
            "source": "database",
            "table_name": table_name,
            "etl_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "error_msg": str(e)
        }

        print(f"ERROR extract_database {table_name}: {e}")
        raise e

    finally:
        # save log
        if log_msg:
            etl_log(log_msg)
        

def extract_spreadsheet(worksheet_name: str, key_file: str):

    try:

        df_data = extract_sheet(
            worksheet_name=worksheet_name,
            key_file=key_file
        )

        log_msg = {
            "step": "staging",
            "process": "extraction",
            "status": "success",
            "source": "spreadsheet",
            "table_name": worksheet_name,
            "etl_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "error_msg": None
        }

        etl_log(log_msg)

        return df_data
        
    except Exception as e:

        log_msg = {
            "step": "staging",
            "process": "extraction",
            "status": "failed",
            "source": "spreadsheet",
            "table_name": worksheet_name,
            "etl_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "error_msg": str(e)
        }

        etl_log(log_msg)
        raise e
    