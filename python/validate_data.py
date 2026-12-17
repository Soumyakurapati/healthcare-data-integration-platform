
import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "datasets"

files = [
    "patients_cleaned.csv",
    "appointments_cleaned.csv",
    "laboratory_cleaned.csv",
    "billing_cleaned.csv"
]

for filename in files:

    df = pd.read_csv(DATA_DIR / filename)

    print("\n" + "=" * 50)
    print(f"VALIDATING: {filename}")
    print("=" * 50)

    print("Total records:", len(df))
    print("Missing values:", df.isnull().sum().sum())
    print("Duplicate rows:", df.duplicated().sum())

    print("Empty ID values:")

    id_columns = [
        col for col in df.columns
        if col.endswith("_id")
    ]

    for column in id_columns:
        print(f"{column}: {df[column].isnull().sum()}")

    print("Validation completed for:", filename)

print("\nAll dataset validation checks completed!")
