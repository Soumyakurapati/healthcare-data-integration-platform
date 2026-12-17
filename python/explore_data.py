
import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "datasets"

files = [
    "patients.csv",
    "appointments.csv",
    "laboratory.csv",
    "billing.csv"
]

date_columns = [
    "registration_date",
    "appointment_date",
    "test_date",
    "bill_date"
]

for filename in files:

    print("\n" + "=" * 60)
    print(f"DATASET: {filename}")
    print("=" * 60)

    df = pd.read_csv(DATA_DIR / filename)

    # Convert date columns
    for column in date_columns:
        if column in df.columns:
            df[column] = pd.to_datetime(
                df[column], errors="coerce"
            )

    print("\nFirst 5 records:")
    print(df.head())

    print("\nDataset information:")
    df.info()

    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nDuplicate records:")
    print(df.duplicated().sum())

    print("\nTotal rows and columns:")
    print(df.shape)
