from src.staging.run import run_etl_staging
from src.warehouse.run import run_etl_warehouse

def main():
    run_etl_staging()
    run_etl_warehouse()

if __name__ == "__main__":
    main()