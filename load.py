from sqlalchemy import create_engine
import logging

def load_data(customers, products, orders):
    try:
        logging.info("Connecting to database...")
        engine = create_engine("sqlite:///retail_etl.db")

        logging.info("Loading customers table...")
        customers.to_sql("customers", engine, if_exists="append", index=False)

        logging.info("Loading products table...")
        products.to_sql("products", engine, if_exists="append", index=False)

        logging.info("Loading orders table...")
        orders.to_sql("orders", engine, if_exists="append", index=False)

        logging.info("Data loaded successfully.")

    except Exception as e:
        logging.error(f"Error during loading: {e}")
        raise
