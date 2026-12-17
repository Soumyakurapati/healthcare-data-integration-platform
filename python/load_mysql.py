
import pandas as pd
import mysql.connector
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_DIR = BASE_DIR / "datasets"

# MySQL database connection
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="sweety",
    database="healthcare_db"
)

cursor = connection.cursor()

# CSV files and corresponding MySQL tables
datasets = {
    "patients.csv": "patients",
    "appointments.csv": "appointments",
    "laboratory.csv": "laboratory",
    "billing.csv": "billing"
}

try:
    for filename, table_name in datasets.items():

        file_path = DATASET_DIR / filename
        df = pd.read_csv(file_path)

        columns = ", ".join(df.columns)
        placeholders = ", ".join(["%s"] * len(df.columns))

        query = f"""
            INSERT INTO {table_name} ({columns})
            VALUES ({placeholders})
        """

        records = [
            tuple(None if pd.isna(value) else value for value in row)
            for row in df.itertuples(index=False, name=None)
        ]

        cursor.executemany(query, records)
        connection.commit()

        print(f"{table_name}: {cursor.rowcount} records inserted successfully")

except Exception as error:
    connection.rollback()
    print("Error loading data:", error)

finally:
    cursor.close()
    connection.close()
    print("MySQL connection closed.")

