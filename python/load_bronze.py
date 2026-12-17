
import pandas as pd
from pathlib import Path
from datetime import datetime, timezone

# Project directories
BASE_DIR = Path(__file__).resolve().parent.parent
SOURCE_DIR = BASE_DIR / "datasets"
BRONZE_DIR = BASE_DIR / "data_lake" / "bronze"

# Create Bronze directory if it doesn't exist
BRONZE_DIR.mkdir(parents=True, exist_ok=True)

# Source datasets
files = [
    "patients.csv",
    "appointments.csv",
    "laboratory.csv",
    "billing.csv"
]

# Load raw datasets into Bronze
for filename in files:

    source_path = SOURCE_DIR / filename
    destination_path = BRONZE_DIR / filename

    df = pd.read_csv(source_path)

    # Add ingestion metadata
    df["source_file"] = filename
    df["ingestion_timestamp"] = datetime.now(
        timezone.utc
    ).isoformat()

    df.to_csv(destination_path, index=False)

    print(f"Loaded {filename} into Bronze")
    print(f"Records: {len(df)}")

print("\nBronze layer ingestion completed!")
