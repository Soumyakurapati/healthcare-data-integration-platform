
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
GOLD_DIR = BASE_DIR / "data_lake" / "gold"
SILVER_DIR = BASE_DIR / "data_lake" / "silver"

files = [
    "patient_summary.csv",
    "appointment_analytics.csv",
    "monthly_appointment_trends.csv",
    "billing_analytics.csv"
]

print("=" * 60)
print("GOLD LAYER VALIDATION")
print("=" * 60)

for filename in files:
    print(f"\nVALIDATING: {filename}")

    df = pd.read_csv(GOLD_DIR / filename)

    print("Total records:", len(df))
    print("Total columns:", len(df.columns))
    print("Missing values:", df.isnull().sum().sum())
    print("Duplicate rows:", df.duplicated().sum())

    print("\nFirst 5 records:")
    print(df.head())

# Check appointment totals
appointments = pd.read_csv(SILVER_DIR / "appointments.csv")
appointment_summary = pd.read_csv(
    GOLD_DIR / "appointment_analytics.csv"
)

source_total = len(appointments)
gold_total = appointment_summary["appointment_count"].sum()

print("\n" + "=" * 60)
print("APPOINTMENT TOTAL CHECK")
print("=" * 60)
print("Silver appointment records:", source_total)
print("Gold appointment records:", gold_total)
print("Totals match:", source_total == gold_total)

# Check billing totals
billing = pd.read_csv(SILVER_DIR / "billing.csv")
billing_summary = pd.read_csv(
    GOLD_DIR / "billing_analytics.csv"
)

source_amount = pd.to_numeric(
    billing["amount"], errors="coerce"
).sum()

gold_amount = billing_summary["total_billed_amount"].sum()

print("\n" + "=" * 60)
print("BILLING TOTAL CHECK")
print("=" * 60)
print("Silver billing amount:", source_amount)
print("Gold billing amount:", gold_amount)
print("Totals match:", abs(source_amount - gold_amount) < 0.01)

print("\nGold Layer validation completed!")
