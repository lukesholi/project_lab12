"""
pipeline/ingest.py
──────────────────
Stage 1 — Data Ingestion

Simulates loading raw sales data from a CSV / database.
Returns a raw, unmodified pandas DataFrame.
"""

import pandas as pd


RAW_RECORDS = [
    {"date": "2024-01-05", "product": "Laptop",  "region": "North", "quantity": 3,    "price": 999.99},
    {"date": "2024-01-07", "product": "Phone",   "region": "South", "quantity": 5,    "price": 499.99},
    {"date": "2024-01-10", "product": "Laptop",  "region": "East",  "quantity": 2,    "price": 999.99},
    {"date": "2024-01-15", "product": "Tablet",  "region": "West",  "quantity": 8,    "price": 299.99},
    {"date": "2024-02-03", "product": "Phone",   "region": "North", "quantity": 10,   "price": 499.99},
    {"date": "2024-02-14", "product": "Laptop",  "region": "South", "quantity": 4,    "price": 999.99},
    {"date": "2024-02-20", "product": "Tablet",  "region": "East",  "quantity": 6,    "price": 299.99},
    {"date": "2024-02-28", "product": "Phone",   "region": "West",  "quantity": 7,    "price": 499.99},
    {"date": "2024-03-05", "product": "Laptop",  "region": "North", "quantity": 5,    "price": 999.99},
    {"date": "2024-03-10", "product": "Tablet",  "region": "South", "quantity": None, "price": 299.99},  # 🐛 missing!
    {"date": "2024-03-18", "product": "Phone",   "region": "East",  "quantity": 9,    "price": 499.99},
    {"date": "2024-03-22", "product": "Laptop",  "region": "West",  "quantity": -1,   "price": 999.99},  # 🐛 bad data!
    {"date": "2024-03-25", "product": "Tablet",  "region": "North", "quantity": 4,    "price": 299.99},
    {"date": "2024-04-02", "product": "Phone",   "region": "South", "quantity": 12,   "price": 499.99},
    {"date": "2024-04-11", "product": "Laptop",  "region": "East",  "quantity": 3,    "price": 999.99},
    {"date": "2024-04-19", "product": "Tablet",  "region": "West",  "quantity": 7,    "price": 299.99},
]


def ingest_data() -> pd.DataFrame:
    """
    Load raw sales records and return an unmodified DataFrame.

    Returns
    -------
    pd.DataFrame
        16-row raw sales table with columns:
        date, product, region, quantity, price
    """
    return pd.DataFrame(RAW_RECORDS)
