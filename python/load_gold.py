
import pandas as pd
from pathlib import Path

# Project directories
BASE_DIR = Path(__file__).resolve().parent.parent
SILVER_DIR = BASE_DIR / "data_lake" / "silver"
GOLD_DIR = BASE_DIR / "data_lake" / "gold"

GOLD_DIR.mkdir(parents=True, exist_ok=True)

# Load Silver datasets
patients = pd.read_csv(SILVER_DIR / "patients.csv")
appointments = pd.read_csv(SILVER_DIR / "appointments.csv")
billing = pd.read_csv(SILVER_DIR / "billing.csv")

# Convert date columns
patients["registration_date"] = pd.to_datetime(
    patients["registration_date"], errors="coerce"
)

appointments["appointment_date"] = pd.to_datetime(
    appointments["appointment_date"], errors="coerce"
)

billing["bill_date"] = pd.to_datetime(
    billing["bill_date"], errors="coerce"
)

# --------------------------------------------------
# 1. PATIENT SUMMARY
# --------------------------------------------------

patients["age_group"] = pd.cut(
    patients["age"],
    bins=[0, 18, 35, 50, 65, float("inf")],
    labels=["0-18", "19-35", "36-50", "51-65", "Above 65"],
    include_lowest=True
)

patient_summary = patients.groupby(
    ["city", "gender", "age_group"],
    observed=True
).size().reset_index(name="patient_count")

patient_summary.to_csv(
    GOLD_DIR / "patient_summary.csv", index=False
)

print("Patient summary created!")


# --------------------------------------------------
# 2. APPOINTMENT ANALYTICS
# --------------------------------------------------

appointments["appointment_month"] = (
    appointments["appointment_date"].dt.to_period("M").astype(str)
)

appointment_analytics = appointments.groupby(
    ["department", "status"],
    dropna=False
).size().reset_index(name="appointment_count")

appointment_analytics.to_csv(
    GOLD_DIR / "appointment_analytics.csv", index=False
)

monthly_appointment_trends = appointments.groupby(
    "appointment_month"
).size().reset_index(name="total_appointments")

monthly_appointment_trends.to_csv(
    GOLD_DIR / "monthly_appointment_trends.csv", index=False
)

print("Appointment analytics created!")


# --------------------------------------------------
# 3. BILLING ANALYTICS
# --------------------------------------------------

billing["amount"] = pd.to_numeric(
    billing["amount"], errors="coerce"
)

billing_analytics = billing.groupby(
    "payment_status",
    dropna=False
).agg(
    bill_count=("bill_id", "count"),
    total_billed_amount=("amount", "sum")
).reset_index()

billing_analytics.to_csv(
    GOLD_DIR / "billing_analytics.csv", index=False
)

print("Billing analytics created!")


# --------------------------------------------------
# COMPLETION
# --------------------------------------------------

print("\nGold Layer processing completed!")

print("\nGold files created:")
for file in GOLD_DIR.glob("*.csv"):
    print(file.name)
