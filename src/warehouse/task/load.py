from pangres import upsert
from datetime import datetime
from dotenv import load_dotenv
import os
from src.helper.connection import db_connection
from src.helper.error_handling import handle_error
from src.log.log import etl_log

load_dotenv(".env")

WH_POSTGRES_DB= os.getenv("WH_POSTGRES_DB")
WH_POSTGRES_HOST= os.getenv("WH_POSTGRES_HOST")
WH_POSTGRES_USER= os.getenv("WH_POSTGRES_USER")
WH_POSTGRES_PASSWORD= os.getenv("WH_POSTGRES_PASSWORD")
WH_POSTGRES_PORT= os.getenv("WH_POSTGRES_PORT")


def load_warehouse(data, schema:str, table_name: str, idx_name:str, source):
    try:
        # create connection to database
        warehouse_connection = db_connection(
            WH_POSTGRES_USER,
            WH_POSTGRES_PASSWORD,
            WH_POSTGRES_HOST,
            WH_POSTGRES_PORT,
            WH_POSTGRES_DB
            
        )

        data = data.set_index(idx_name)

        upsert(con = warehouse_connection,
                df = data,
                table_name = table_name,
                schema = schema,
                if_row_exists = "update")

        log_msg = {
                "step" : "warehouse",
                "process":"load",
                "status": "success",
                "source": source,
                "table_name": table_name,
                "etl_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
    except Exception as e:

        log_msg = {
            "step" : "warehouse",
            "process":"load",
            "status": "failed",
            "source": source,
            "table_name": table_name,
            "etl_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S") ,
            "error_msg": str(e)
        }

        try:
            handle_error(data = data, bucket_name='error-paccafe', table_name= table_name)
        except Exception as e:
            print(e)
    finally:
        etl_log(log_msg)

