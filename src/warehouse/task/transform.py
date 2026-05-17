from src.log.log import etl_log
from datetime import datetime
import pandas as pd

def transform_customer(data):
    log_msg = {}
    try:
        data = data.rename(columns={"customer_id":"customer_nk"})
        data = data.drop_duplicates()

        log_msg = {
                "step" : "transformation",
                "status": "success",
                "source": "staging",
                "table_name": "stg_customers",
                "etl_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }

        return data
    
    except Exception as e:
        log_msg = {
            "step" : "transformation",
            "status": "failed",
            "source": "staging",
            "table_name": "stg_customers",
            "etl_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "error_msg": str(e)
            }
        
    finally:
        if log_msg:
            etl_log(log_msg)

def transform_employees(data):
    log_msg = {}

    VALID_ROLES = [
    "Waitress",
    "Cashier",
    "Manager",
    "Waiter",
    "Barista"
]

    try:
        data = data.rename(columns={"employee_id":"employee_nk"})
        data = data.drop_duplicates()

        str_cols = data.select_dtypes(include="object").columns

        for col in str_cols:
            data[col] = data[col].astype(str).str.strip()

        data["role"] = data["role"].str.title()

        data["role"] = data["role"].apply(
        lambda x: x if x in VALID_ROLES else "Unknown"
        )

        data["email"] = data["email"].str.lower()

        data = data[
            data["email"].str.contains("@", na=False)
        ]

        data["hire_date"] = pd.to_datetime(data["hire_date"])
        data["created_at"] = pd.to_datetime(data["created_at"])

        log_msg = {
                "step" : "transformation",
                "status": "success",
                "source": "staging",
                "table_name": "stg_employees",
                "etl_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }

        return data
    
    except Exception as e:
        log_msg = {
            "step" : "transformation",
            "status": "failed",
            "source": "staging",
            "table_name": "stg_employees",
            "etl_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "error_msg": str(e)
            }
        
    finally:
        if log_msg:
            etl_log(log_msg)

def transform_inventory_tracking(data):
    log_msg = {}

    VALID_REASONS = [
        "Restock",
        "Damaged",
        "Expired"
    ]

    try:
        data = data.rename(columns={"tracking_id":"tracking_nk"})
        data = data.drop_duplicates()

        str_cols = data.select_dtypes(include="object").columns

        for col in str_cols:
            data[col] = data[col].astype(str).str.strip()

        data["reason"] = data["reason"].str.title()

        data["reason"] = data["reason"].apply(
            lambda x: x if x in VALID_REASONS else "Unknown"
        )

        data["quantity_change"] = data["quantity_change"].astype(int)

        log_msg = {
            "step": "transformation",
            "status": "success",
            "source": "staging",
            "table_name": "stg_inventory_tracking",
            "etl_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

        return data

    except Exception as e:
        log_msg = {
            "step" : "transformation",
            "status": "failed",
            "source": "staging",
            "table_name": "stg_inventory_tracking",
            "etl_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "error_msg": str(e)
            }
    finally:
        if log_msg:
            etl_log(log_msg)

def transform_order_detail(data):
    log_msg = {}

    try:
        data = data.rename(columns={"order_detail_id":"order_detail_nk"})
        data = data.drop_duplicates()

        log_msg = {
            "step": "transformation",
            "status": "success",
            "source": "staging",
            "table_name": "stg_order_detail",
            "etl_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

        return data
    
    except Exception as e:
        log_msg = {
            "step" : "transformation",
            "status": "failed",
            "source": "staging",
            "table_name": "stg_order_detail",
            "etl_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "error_msg": str(e)
            }
    finally:
        if log_msg:
            etl_log(log_msg)

def transform_order(data):
    log_msg = {}

    VALID_PAYMENT_METHODS = [
    "Cash",
    "Debit Card",
    "Credit Card"
    ]

    VALID_ORDER_STATUS = [
    "Completed",
    "Pending",
    "Cancelled"
    ]

    try:
        data = data.rename(columns={"order_id":"order_nk"})
        data = data.drop_duplicates()

        str_cols = data.select_dtypes(include="object").columns

        for col in str_cols:
            data[col] = data[col].astype(str).str.strip()

        data["payment_method"] = data["payment_method"].str.strip().str.title()

        data["payment_method"] = data["payment_method"].apply(
            lambda x: x if x in VALID_PAYMENT_METHODS else "Unknown"
        )

        data["order_status"] = (data["order_status"].str.strip().str.title()
        )

        data["order_status"] = data["order_status"].apply(
            lambda x: x if x in VALID_ORDER_STATUS else "Unknown"
        )

        data["customer_id"] = data["customer_id"].astype("Int64")

        data = data[data["total_amount"] >= 0]

        data["order_date"] = pd.to_datetime(data["order_date"])
        data["created_at"] = pd.to_datetime(data["created_at"])

        log_msg = {
            "step": "transformation",
            "status": "success",
            "source": "staging",
            "table_name": "stg_orders",
            "etl_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

        return data
    
    except Exception as e:
        log_msg = {
            "step" : "transformation",
            "status": "failed",
            "source": "staging",
            "table_name": "stg_orders",
            "etl_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "error_msg": str(e)
            }
    finally:
        if log_msg:
            etl_log(log_msg)

def transform_products(data):
    log_msg = {}

    try:
        data = data.rename(columns={"product_id":"product_nk"})
        data = data.drop_duplicates()

        str_cols = data.select_dtypes(include="object").columns

        for col in str_cols:
            data[col] = data[col].astype(str).str.strip()

        data["unit_price"] = data["unit_price"].str.replace("$", "", regex=False).astype(float)


        data["cost_price"] = data["cost_price"].str.replace("$", "", regex=False).astype(float)

        data["in_stock"] = data["in_stock"].map({
                                    "Yes": 1,
                                    "No": 0
                                })
        data = data[data["unit_price"] >= data["cost_price"]]

        log_msg = {
            "step": "transformation",
            "status": "success",
            "source": "staging",
            "table_name": "stg_products",
            "etl_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

        return data
    
    except Exception as e:
        log_msg = {
            "step" : "transformation",
            "status": "failed",
            "source": "staging",
            "table_name": "stg_products",
            "etl_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "error_msg": str(e)
            }
    finally:
        if log_msg:
            etl_log(log_msg)

def transform_store_branch(data):
    log_msg = {}

    try:

        # rename key
        data = data.rename(columns={"store_id": "store_nk"})

        data = data.drop_duplicates()

        str_cols = data.select_dtypes(include="object").columns

        for col in str_cols:
            data[col] = data[col].astype(str).str.strip()

        data["store_name"] = data["store_name"].str.title()

        data["store_nk"] = data["store_nk"].astype(int)

        data["created_at"] = pd.to_datetime(data["created_at"])

        log_msg = {
            "step": "transformation",
            "status": "success",
            "source": "staging",
            "table_name": "stg_store_branch",
            "etl_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

        return data

    except Exception as e:

        log_msg = {
            "step": "transformation",
            "status": "failed",
            "source": "staging",
            "table_name": "stg_store_branch",
            "etl_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "error_msg": str(e)
        }

        print(f"ERROR transform_store_branch: {e}")

    finally:
        if log_msg:
            etl_log(log_msg)