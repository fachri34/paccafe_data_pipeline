from pangres import upsert
from datetime import datetime
from dotenv import load_dotenv
import os
from src.helper.connection import db_connection
from src.helper.error_handling import handle_error
from src.log.log import etl_log

load_dotenv(".env")

STG_POSTGRES_DB= os.getenv("STG_POSTGRES_DB")
STG_POSTGRES_HOST= os.getenv("STG_POSTGRES_HOST")
STG_POSTGRES_USER= os.getenv("STG_POSTGRES_USER")
STG_POSTGRES_PASSWORD= os.getenv("STG_POSTGRES_PASSWORD")
STG_POSTGRES_PORT= os.getenv("STG_POSTGRES_PORT")


def load_staging(data, schema:str, table_name: str, idx_name:str, source):
    try:
        # create connection to database
        staging_connection = db_connection(
            STG_POSTGRES_USER,
            STG_POSTGRES_PASSWORD,
            STG_POSTGRES_HOST,
            STG_POSTGRES_PORT,
            STG_POSTGRES_DB
            
        )

        # set data index or primary key
        data = data.set_index(idx_name)

        # Do upsert (Update for existing data and Insert for new data)
        upsert(con = staging_connection,
                df = data,
                table_name = table_name,
                schema = schema,
                if_row_exists = "update")

        #create success log message
        log_msg = {
                "step" : "staging",
                "process":"load",
                "status": "success",
                "source": source,
                "table_name": table_name,
                "etl_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")  # Current timestamp
            }
        # return data
    except Exception as e:

        #create fail log message
        log_msg = {
            "step" : "staging",
            "process":"load",
            "status": "failed",
            "source": source,
            "table_name": table_name,
            "etl_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S") , # Current timestamp
            "error_msg": str(e)
        }

        # Handling error: save data to Object Storage
        try:
            handle_error(data = data, bucket_name='error-paccafe', table_name= table_name)
        except Exception as e:
            print(e)
    finally:
        etl_log(log_msg)

