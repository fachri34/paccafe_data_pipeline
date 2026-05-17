import logging
from src.warehouse.task.extract import extract_staging
from src.warehouse.task.load import load_warehouse
from src.warehouse.task.transform import (
    transform_customer,
    transform_employees,
    transform_inventory_tracking,
    transform_order,
    transform_order_detail,
    transform_products,
    transform_store_branch
)

logging.basicConfig(level=logging.INFO)

TABLES = {
    "stg_customers": {
        "transform": transform_customer,
        "idx_name": "customer_nk",
        "table_load": "customers"
    },
    "stg_orders": {
        "transform": transform_order,
        "idx_name": "order_nk",
        "table_load": "orders"
    },
    "stg_order_details": {
        "transform": transform_order_detail,
        "idx_name": "order_detail_nk",
        "table_load": "order_details"
    },
    "stg_products": {
        "transform": transform_products,
        "idx_name": "product_nk",
        "table_load": "products"
    },
    "stg_employees": {
        "transform": transform_employees,
        "idx_name": "employee_nk",
        "table_load": "employees"
    },
    "stg_inventory_tracking": {
        "transform": transform_inventory_tracking,
        "idx_name": "tracking_nk",
        "table_load": "inventory_tracking"
    },
    "stg_store_branch": {
        "transform": transform_store_branch,
        "idx_name": "store_nk",
        "table_load": "store_branch"
    }
}


def run_etl_warehouse():

    for table_name, config in TABLES.items():

        try:
            logging.info(f"Processing warehouse table: {table_name}")

            df_staging = extract_staging(table_name)

            if df_staging is None or df_staging.empty:
                logging.warning(f"No data for table: {table_name}")
                continue

            logging.info(f"Extracted {len(df_staging)} rows")

            transform_func = config.get("transform")
            df_transformed = transform_func(df_staging)

            if df_transformed is None or df_transformed.empty:
                logging.warning(f"Empty after transform: {table_name}")
                continue

            logging.info(f"Transformed {len(df_transformed)} rows")

            load_warehouse(
                data=df_transformed,
                schema="warehouse",
                table_name=f"dwh_{config["table_load"]}",
                idx_name=config["idx_name"],
                source="staging"
            )

            logging.info(f"✅ Success warehouse load: {table_name}")

        except Exception as e:
            logging.error(f"Failed warehouse table {table_name}: {e}")

    logging.info("Warehouse ETL Finished")