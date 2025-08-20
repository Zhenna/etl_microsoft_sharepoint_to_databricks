from typing import Optional
import pandas as pd


def write_delta_from_pdf(pdf: pd.DataFrame, target_table: str):
    from pyspark.sql import SparkSession, functions as F

    spark = SparkSession.builder.getOrCreate()
    if pdf.empty:
        # create an empty table if not exists
        spark.range(0).limit(0).write.mode("overwrite").format("delta").saveAsTable(
            target_table
        )
        return
    df = spark.createDataFrame(pdf)
    # 👉 Add your casting here, e.g.:
    # df = df.withColumn("amount", F.col("amount").cast("double"))
    df.write.mode("overwrite").format("delta").saveAsTable(target_table)
