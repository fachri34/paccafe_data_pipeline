import pandas as pd
import sqlalchemy
from src.helper.connection import db_connection
from src.helper.read_sql import read_sql
import os
from dotenv import load_dotenv

load_dotenv('.env')

LOG_POSTGRES_HOST = os.getenv("LOG_POSTGRES_HOST")
LOG_POSTGRES_USER = os.getenv("LOG_POSTGRES_USER")
LOG_POSTGRES_PASSWORD = os.getenv("LOG_POSTGRES_PASSWORD")
LOG_POSTGRES_DB = os.getenv("LOG_POSTGRES_DB")
LOG_POSTGRES_PORT = os.getenv("LOG_POSTGRES_PORT")

def get_log_connection():

    return db_connection(
        user=LOG_POSTGRES_USER,
        password=LOG_POSTGRES_PASSWORD,
        host=LOG_POSTGRES_HOST,
        port=LOG_POSTGRES_PORT,
        db=LOG_POSTGRES_DB
    )
def etl_log(log_msg: dict):
    try:
        # create connection to database
        log_connection = get_log_connection()
        # convert dictionary to dataframe
        df_log = pd.DataFrame([log_msg])

        #extract data log
        df_log.to_sql(name = "etl_log",
                        con = log_connection,
                        if_exists = "append",
                        index = False)
    except Exception as e:
        print("Can't save your log message. Cause: ", str(e))


def read_etl_log(filter_params: dict):
    """
    function read_etl_log that reads log information from the etl_log table and extracts the maximum etl_date for a specific process, step, table name, and status.
    """
    try:
        # create connection to database
        log_connection = get_log_connection()

        # To help with the incremental process, get the etl_date from the relevant process
        query = sqlalchemy.text(read_sql("log"))

        # Execute the query with pd.read_sql
        df = pd.read_sql(sql=query, con=log_connection, params=filter_params)

        #return extracted data
        return df
    except Exception as e:
        print("Can't execute your query. Cause: ", str(e))
