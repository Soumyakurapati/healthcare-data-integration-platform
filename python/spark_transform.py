import pandas as pd
from pathlib import Path
import shutil

from pyspark.sql import SparkSession
from pyspark.sql.functions import (
    col, count, sum as spark_sum, when, date_format, to_date
)

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
SILVER_DIR = BASE_DIR / "data_lake" / "silver"
GOLD_DIR = BASE_DIR / "data_lake" / "gold"

GOLD_DIR.mkdir(parents=True, exist_ok=True)

# Start Spark
spark = (
    SparkSession.builder
    .appName("HealthcareDataEngineering")
    .master("local[*]")
    .getOrCreate()
)

spark.sparkContext.setLogLevel("ERROR")

print("\nHealthcare PySpark ETL Started")

# Read Silver datasets
patients = spark.read.option("header", True).option(
    "inferSchema", True
).csv(str(SILVER_DIR / "patients.csv"))

appointments = spark.read.option("header", True).option(
    "inferSchema", True
).csv(str(SILVER_DIR / "appointments.csv"))

billing = spark.read.option("header", True).option(
    "inferSchema", True
).csv(str(SILVER_DIR / "billing.csv"))

print("Silver datasets loaded successfully")

# 1. Patient Summary
patient_summary = (
    patients
    .withColumn(
        "age_group",
        when(col("age") <= 18, "0-18")
        .when(col("age") <= 35, "19-35")
        .when(col("age") <= 50, "36-50")
        .when(col("age") <= 65, "51-65")
        .otherwise("Above 65")
    )
    .groupBy("city", "gender", "age_group")
    .agg(count("patient_id").alias("patient_count"))
)

# 2. Appointment Analytics
appointment_analytics = (
    appointments
    .groupBy("department", "status")
    .agg(count("appointment_id").alias("appointment_count"))
)

# 3. Monthly Appointment Trends
monthly_trends = (
    appointments
    .withColumn(
        "appointment_date",
        to_date(col("appointment_date"))
    )
    .withColumn(
        "appointment_month",
        date_format(col("appointment_date"), "yyyy-MM")
    )
    .groupBy("appointment_month")
    .agg(count("appointment_id").alias("total_appointments"))
    .orderBy("appointment_month")
)

# 4. Billing Analytics
billing_analytics = (
    billing
    .groupBy("payment_status")
    .agg(
        count("bill_id").alias("bill_count"),
        spark_sum("amount").alias("total_billed_amount")
    )
)

# Export Spark DataFrames as individual CSV files

def save_csv(dataframe, filename):
    output_file = GOLD_DIR / filename

    # Convert Spark DataFrame to Pandas and save as CSV
    pandas_df = dataframe.toPandas()
    pandas_df.to_csv(output_file, index=False)

    print(f"Created: {output_file.name}")



save_csv(patient_summary, "patient_summary.csv")
save_csv(appointment_analytics, "appointment_analytics.csv")
save_csv(monthly_trends, "monthly_appointment_trends.csv")
save_csv(billing_analytics, "billing_analytics.csv")

print("\nPySpark ETL completed successfully!")

print("Patients:", patients.count())
print("Appointments:", appointments.count())
print("Billing records:", billing.count())

spark.stop()
