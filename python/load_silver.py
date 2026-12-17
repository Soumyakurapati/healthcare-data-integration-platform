
import pandas as pd
from pathlib import Path

# Project directories
BASE_DIR = Path(__file__).resolve().parent.parent

BRONZE_DIR = BASE_DIR / "data_lake" / "bronze"
SILVER_DIR = BASE_DIR / "data_lake" / "silver"

SILVER_DIR.mkdir(parents=True, exist_ok=True)

# Dataset names
files = [
    "patients.csv",
    "appointments.csv",
    "laboratory.csv",
    "billing.csv"
]

for filename in files:

    print(f"\nProcessing: {filename}")

    # Read Bronze dataset
    df = pd.read_csv(BRONZE_DIR / filename)

    original_count = len(df)

    # Remove duplicate records
    id_column = {
        "patients.csv": "patient_id",
        "appointments.csv": "appointment_id",
        "laboratory.csv": "test_id",
        "billing.csv": "bill_id"
    }[filename]

    df = df.drop_duplicates(subset=[id_column])

    # Remove records with missing essential IDs
    required_ids = {
        "patients.csv": ["patient_id"],
        "appointments.csv": ["appointment_id", "patient_id"],
        "laboratory.csv": ["test_id", "appointment_id", "patient_id"],
        "billing.csv": ["bill_id", "appointment_id", "patient_id"]
    }[filename]

    df = df.dropna(subset=required_ids)

    # Convert date columns
    date_columns = [
        "registration_date",
        "appointment_date",
        "test_date",
        "bill_date"
    ]

    for column in date_columns:
        if column in df.columns:
            df[column] = pd.to_datetime(
                df[column], errors="coerce"
            )

    # Save transformed data into Silver
    output_path = SILVER_DIR / filename
    df.to_csv(output_path, index=False)

    print("Original records:", original_count)
    print("Silver records:", len(df))
    print("Records removed:", original_count - len(df))
    print("Saved to:", output_path)

print("\nSilver layer transformation completed!")
