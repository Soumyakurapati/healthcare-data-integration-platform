
import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "datasets"

# Load all datasets
patients = pd.read_csv(DATA_DIR / "patients.csv")
appointments = pd.read_csv(DATA_DIR / "appointments.csv")
laboratory = pd.read_csv(DATA_DIR / "laboratory.csv")
billing = pd.read_csv(DATA_DIR / "billing.csv")

# Convert date columns
patients["registration_date"] = pd.to_datetime(
    patients["registration_date"], errors="coerce"
)

appointments["appointment_date"] = pd.to_datetime(
    appointments["appointment_date"], errors="coerce"
)

laboratory["test_date"] = pd.to_datetime(
    laboratory["test_date"], errors="coerce"
)

billing["bill_date"] = pd.to_datetime(
    billing["bill_date"], errors="coerce"
)

# Remove duplicate IDs
patients = patients.drop_duplicates(subset=["patient_id"])
appointments = appointments.drop_duplicates(subset=["appointment_id"])
laboratory = laboratory.drop_duplicates(subset=["test_id"])
billing = billing.drop_duplicates(subset=["bill_id"])

# Remove rows with missing essential IDs
patients = patients.dropna(subset=["patient_id"])
appointments = appointments.dropna(
    subset=["appointment_id", "patient_id"]
)
laboratory = laboratory.dropna(
    subset=["test_id", "appointment_id", "patient_id"]
)
billing = billing.dropna(
    subset=["bill_id", "appointment_id", "patient_id"]
)

# Save cleaned files
cleaned_datasets = {
    "patients_cleaned.csv": patients,
    "appointments_cleaned.csv": appointments,
    "laboratory_cleaned.csv": laboratory,
    "billing_cleaned.csv": billing
}

for filename, df in cleaned_datasets.items():
    df.to_csv(DATA_DIR / filename, index=False)
    print(f"{filename}: {len(df)} records saved")

print("\nData cleaning completed successfully!")
