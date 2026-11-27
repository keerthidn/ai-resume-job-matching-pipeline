import os
import sys
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, lower, trim, regexp_replace, current_timestamp

# Ensure PySpark uses Python 3.12 on Windows
os.environ["PYSPARK_PYTHON"] = sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable

def run_etl():
    spark = SparkSession.builder \
        .appName("Resume_Job_ETL_Pipeline") \
        .master("local[*]") \
        .getOrCreate()

    raw_resumes = [
        ("R001", "  Python, SQL, PySpark, Azure Data Factory, ETL  ", "Hyderabad"),
        ("R002", "Java, Spring Boot, Microservices, AWS!!", "Bengaluru"),
        ("R001", "  Python, SQL, PySpark, Azure Data Factory, ETL  ", "Hyderabad"),
        ("R003", "Python, Pandas, ChromaDB, RAG, SQL Server", "Hyderabad"),
        ("R004", None, "Chennai")
    ]

    columns = ["candidate_id", "raw_skills", "location"]
    df = spark.createDataFrame(raw_resumes, columns)

    # PySpark Data Cleaning & Transformation
    cleaned_df = (
        df.dropna(subset=["raw_skills"])
          .dropDuplicates(["candidate_id"])
          .withColumn("clean_skills", lower(trim(regexp_replace(col("raw_skills"), "[^a-zA-Z0-9, ]", ""))))
          .withColumn("processed_at", current_timestamp())
          .select("candidate_id", "clean_skills", "location", "processed_at")
    )

    print("=== Cleaned Resume Data ===")
    cleaned_df.show(truncate=False)

    # Save partitioned Parquet natively via PyArrow (avoids Windows Hadoop winutils issue)
    os.makedirs("data", exist_ok=True)
    output_path = "data/processed_resumes.parquet"
    cleaned_df.toPandas().to_parquet(output_path, index=False)
    print(f"ETL completed. Parquet saved to: {output_path}")

    spark.stop()

if __name__ == "__main__":
    run_etl()