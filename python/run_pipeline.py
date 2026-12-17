
import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
PYTHON_DIR = BASE_DIR / "python"

scripts = [
    "clean_data.py",
    "validate_data.py",
    "load_bronze.py",
    "load_silver.py",
    "load_gold.py",
    "spark_transform.py",
    "validate_gold.py"
]

print("\n===================================")
print(" HEALTHCARE ETL PIPELINE STARTED")
print("===================================\n")

for script in scripts:
    script_path = PYTHON_DIR / script

    print(f"\nRunning: {script}")
    print("-" * 45)

    subprocess.run(
        [sys.executable, str(script_path)],
        cwd=BASE_DIR,
        check=True
    )

    print(f"Completed: {script}")

print("\n===================================")
print(" ALL PIPELINE STAGES COMPLETED!")
print("===================================")
