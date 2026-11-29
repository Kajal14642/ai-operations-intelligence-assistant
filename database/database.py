import pandas as pd
import sqlite3
from pathlib import Path

DATABASE_PATH = Path(__file__).parent / "operations.db"


def get_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    return connection
def create_tables():

    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS clean_records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            employee_id TEXT,
            employee_name TEXT,
            region TEXT,
            month TEXT,
            revenue_lakh REAL,
            target_lakh REAL,
            onboarding_count INTEGER
        )
    """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS upload_batches (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            file_hash TEXT UNIQUE,
            file_name TEXT,
            status TEXT,
            uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    connection = get_connection()

    # First table
    connection.execute("""
        CREATE TABLE IF NOT EXISTS clean_records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            employee_id TEXT,
            employee_name TEXT,
            region TEXT,
            month TEXT,
            revenue_lakh REAL,
            target_lakh REAL,
            onboarding_count INTEGER
        )
    """)

    # Second table
    connection.execute("""
        CREATE TABLE IF NOT EXISTS exception_records (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            employee_id TEXT,
            employee_name TEXT,
            region TEXT,
            month TEXT,
            revenue_lakh REAL,
            target_lakh REAL,
            onboarding_count INTEGER,
            exception_reason TEXT
        )
    """)

    connection.commit()
    connection.close()
def save_records(data, table_name):

    allowed_tables = [
        "clean_records",
        "exception_records"
    ]
    
    if table_name not in allowed_tables:
        raise ValueError("Invalid table name")

    connection = get_connection()

    try:
        data.to_sql(
            name=table_name,
            con=connection,
            if_exists="append",
            index=False
        )

    finally:
        connection.close()
def read_records(table_name):

    allowed_tables = [
        "clean_records",
        "exception_records"
    ]

    if table_name not in allowed_tables:
        raise ValueError("Invalid table name")

    connection = get_connection()

    try:
        data = pd.read_sql_query(
            f"SELECT * FROM {table_name}",
            connection
        )

        return data

    finally:
        connection.close()