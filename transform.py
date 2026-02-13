import pandas as pd
import logging

def handle_missing_values(df):
    logging.info("Handling missing values...")
    df = df.dropna(subset=['CustomerID'])
    df['Description'] = df['Description'].fillna('Unknown')
    return df


def remove_duplicates(df):
    logging.info("Removing duplicate records...")
    before = len(df)
    df = df.drop_duplicates()
    after = len(df)
    logging.info(f"Removed {before - after} duplicate rows")
    return df


def fix_data_types(df):
    logging.info("Fixing data types...")
    df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'], errors='coerce')
    df['CustomerID'] = df['CustomerID'].astype(int)
    df['Quantity'] = df['Quantity'].astype(int)
    df['UnitPrice'] = df['UnitPrice'].astype(float)
    return df


def apply_business_rules(df):
    logging.info("Applying business rules...")
    df = df[(df['Quantity'] > 0) & (df['UnitPrice'] > 0)]
    return df


def add_total_amount(df):
    logging.info("Creating TotalAmount column...")
    df['TotalAmount'] = df['Quantity'] * df['UnitPrice']
    return df


def validate_data(df):
    logging.info("Validating transformed data...")

    if df.empty:
        raise ValueError("Transformed dataframe is empty!")

    if (df['TotalAmount'] < 0).any():
        raise ValueError("Negative revenue found!")

    logging.info("Data validation passed.")
    return df


def create_tables(df):
    logging.info("Creating dimension and fact tables...")
    customers = df[['CustomerID', 'Country']].drop_duplicates()
    products = df[['StockCode', 'Description']].drop_duplicates()
    orders = df[['InvoiceNo', 'InvoiceDate', 'CustomerID',
                 'StockCode', 'Quantity', 'TotalAmount']]
    return customers, products, orders
