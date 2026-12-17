
import pandas as pd
import numpy as np
from pathlib import Path

# Reproducible synthetic healthcare data
rng = np.random.default_rng(42)

# Dataset folder location
DATA_DIR = Path(__file__).resolve().parent.parent / "datasets"
DATA_DIR.mkdir(exist_ok=True)

# =====================================
# 1. PATIENT DATASET
# =====================================

cities = ["Hyderabad", "Bengaluru", "Chennai", "Mumbai", "Pune"]
genders = ["Male", "Female", "Other"]

patients = pd.DataFrame({
    "patient_id": [f"P{i:04d}" for i in range(1, 1001)],
    "age": rng.integers(1, 90, 1000),
    "gender": rng.choice(genders, 1000),
    "city": rng.choice(cities, 1000),
    "registration_date": pd.to_datetime(
        rng.choice(
            pd.date_range("2025-01-01", "2026-12-01"),
            1000
        )
    )
})

# =====================================
# 2. APPOINTMENT DATASET
# =====================================

departments = [
    "Cardiology",
    "Neurology",
    "Orthopedics",
    "Dermatology",
    "General Medicine"
]

appointments = pd.DataFrame({
    "appointment_id": [
        f"A{i:05d}" for i in range(1, 2001)
    ],
    "patient_id": rng.choice(
        patients["patient_id"], 2000
    ),
    "doctor_id": [
        f"D{rng.integers(1, 31):03d}"
        for _ in range(2000)
    ],
    "appointment_date": pd.to_datetime(
        rng.choice(
            pd.date_range("2025-01-01", "2026-12-15"),
            2000
        )
    ),
    "department": rng.choice(departments, 2000),
    "status": rng.choice(
        ["Completed", "Cancelled", "Scheduled"],
        2000,
        p=[0.70, 0.15, 0.15]
    )
})

# =====================================
# 3. LABORATORY DATASET
# =====================================

selected_appointments = appointments.sample(
    n=1500,
    random_state=42
).reset_index(drop=True)

laboratory = pd.DataFrame({
    "test_id": [
        f"T{i:05d}" for i in range(1, 1501)
    ],
    "appointment_id": selected_appointments["appointment_id"],
    "patient_id": selected_appointments["patient_id"],
    "test_type": rng.choice(
        [
            "Blood Test",
            "Urine Test",
            "Lipid Profile",
            "Thyroid Test",
            "Blood Sugar"
        ],
        1500
    ),
    "test_date": selected_appointments["appointment_date"],
    "result_status": rng.choice(
        ["Completed", "Pending"],
        1500,
        p=[0.85, 0.15]
    )
})

# =====================================
# 4. BILLING DATASET
# =====================================

billing = pd.DataFrame({
    "bill_id": [
        f"B{i:05d}" for i in range(1, 2001)
    ],
    "appointment_id": appointments["appointment_id"],
    "patient_id": appointments["patient_id"],
    "bill_date": appointments["appointment_date"],
    "amount": rng.integers(300, 10001, 2000),
    "payment_status": rng.choice(
        ["Paid", "Pending", "Failed"],
        2000,
        p=[0.75, 0.20, 0.05]
    )
})

# =====================================
# 5. SAVE ALL DATASETS
# =====================================

datasets = {
    "patients.csv": patients,
    "appointments.csv": appointments,
    "laboratory.csv": laboratory,
    "billing.csv": billing
}

for filename, dataframe in datasets.items():
    file_path = DATA_DIR / filename

    dataframe.to_csv(file_path, index=False)

    print(
        f"Created {filename}: "
        f"{len(dataframe)} records"
    )

print("\nAll healthcare datasets generated successfully!")
print(f"Saved in: {DATA_DIR}")
