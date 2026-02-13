import pandas as pd
import logging

logging.basicConfig(level=logging.INFO)

def extract_data(file_path):
    try:
        logging.info("Starting data extraction...")
        df = pd.read_excel(r"E:/UPGRAD/sql/Projects/archive (1)/online+retail/data/raw/Online Retail.xlsx")
        logging.info(f"Data extracted successfully. Rows: {len(df)}")
        return df
    except Exception as e:
        logging.error(f"Error during extraction: {e}")
        raise
