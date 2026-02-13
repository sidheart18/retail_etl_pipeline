import logging
from scripts.extract import extract_data
from scripts.transform import (
    handle_missing_values,
    remove_duplicates,
    fix_data_types,
    apply_business_rules,
    add_total_amount,
    validate_data,
    create_tables
)
from scripts.load import load_data

logging.basicConfig(
    filename="etl.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def run_pipeline():
    try:
        logging.info("ETL Pipeline Started")

        df = extract_data("data/raw/online_retail.xlsx")

        df = handle_missing_values(df)
        df = remove_duplicates(df)
        df = fix_data_types(df)
        df = apply_business_rules(df)
        df = add_total_amount(df)
        df = validate_data(df)

        customers, products, orders = create_tables(df)

        load_data(customers, products, orders)

        logging.info("ETL Pipeline Completed Successfully")

    except Exception as e:
        logging.error(f"Pipeline failed: {e}")
        print("ETL Pipeline Failed. Check logs.")

if __name__ == "__main__":
    run_pipeline()
