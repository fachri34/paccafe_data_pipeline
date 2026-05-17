import logging
from src.staging.task.extract import extract_database, extract_spreadsheet
from src.staging.task.load import load_staging
from dotenv import load_dotenv
import os

load_dotenv(".env")

KEY_CATEGORY = os.getenv("KEY_CATEGORY")

TABLES = {

    "customers": {
        "idx_name": "customer_id",
        "source": "postgres"
    },

    "employees": {
        "idx_name": "employee_id",
        "source": "postgres"
    },

    "inventory_tracking": {
        "idx_name": "tracking_id",
        "source": "postgres"
    },

    "order_details": {
        "idx_name": "order_detail_id",
        "source": "postgres"
    },

    "orders": {
        "idx_name": "order_id",
        "source": "postgres"
    },

    "products": {
        "idx_name": "product_id",
        "source": "postgres"
    },

    "store_branch": {
        "idx_name": "store_id",
        "source": "spreadsheet",
        "worksheet_name": "store_branch"
    }
}


SOURCE_FUNCTIONS = {
    "postgres": extract_database,
    "spreadsheet": extract_spreadsheet
}


def run_etl_staging():

    staged_data = {}

    for table, table_config in TABLES.items():

        source = table_config["source"]
        idx_name = table_config["idx_name"]

        try:

            logging.info(f"Processing table: {table}")

            extract_function = SOURCE_FUNCTIONS[source]

            if source == "postgres":

                raw_df = extract_function(table)

            elif source == "spreadsheet":

                raw_df = extract_function(
                    worksheet_name=table_config["worksheet_name"],
                    key_file=KEY_CATEGORY
                )

            else:
                raise ValueError(f"Unknown source: {source}")

            staged_df = load_staging(
                data=raw_df,
                schema="staging",
                table_name=f"stg_{table}",
                idx_name=idx_name,
                source=source
            )

            staged_data[table] = staged_df

            logging.info(f"Success processing table: {table}")

        except Exception as e:

            logging.exception(f"Failed processing {table}: {e}")

    return staged_data