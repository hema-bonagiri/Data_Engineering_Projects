from pyspark import pipelines as dp
from pyspark.sql import functions as F

@dp.materialized_view(name="gold_vehicle_performance")
def gold_vehicle_performance():
    deliveries = spark.read.table("silver_deliveries")
    vehicles = spark.read.table("silver_vehicles")
    df = deliveries.join(
        vehicles.select(
            "vehicle_id",
            "registration_number",
            "vehicle_type",
            "hub_id",
            "hub_name",
            "capacity_kg"
        ),
        on="vehicle_id",
        how="left"
    )


    df = (
        df
        .withColumn(
            "is_on_time",
            (F.col("delivery_status") == "DELIVERED") &
            (F.col("actual_delivery_time") <= F.col("promised_delivery_time"))
        )
        .withColumn(
            "is_late",
            (F.col("delivery_status") == "DELIVERED") &
            (F.col("actual_delivery_time") > F.col("promised_delivery_time"))
        )
        .withColumn(
            "delay_minutes",
            F.when(
                F.col("is_late"),
                (
                    F.unix_timestamp("actual_delivery_time") -
                    F.unix_timestamp("promised_delivery_time")
                ) / 60
            )
        )
    )


    df = (
        df
        .withColumn(
            "load_utilization",
            F.col("package_weight_kg") /
            F.col("capacity_kg") * 100
        )
        .withColumn(
            "registration_number",
            F.coalesce(F.col("registration_number"), F.lit("UNKNOWN"))
        )
        .withColumn(
            "vehicle_type",
            F.coalesce(F.col("vehicle_type"), F.lit("UNKNOWN"))
        )
        .withColumn(
            "hub_id",
            F.coalesce(F.col("hub_id"), F.lit("UNKNOWN"))
        )
        .withColumn(
            "hub_name",
            F.coalesce(F.col("hub_name"), F.lit("Unknown"))
        )
    )


    result = (
        df
        .groupBy(
            "vehicle_id",
            "registration_number",
            "vehicle_type",
            "hub_id",
            "hub_name",
            "capacity_kg"
        )
        .agg(
            F.count("delivery_id").alias("total_deliveries"),
            F.sum(
                F.when(F.col("delivery_status") == "DELIVERED", 1)
                .otherwise(0)
            ).alias("delivered_deliveries"),
            F.sum(
                F.when(F.col("is_on_time"), 1).otherwise(0)
            ).alias("on_time_deliveries"),
            F.sum(
                F.when(F.col("is_late"), 1).otherwise(0)
            ).alias("late_deliveries"),
            F.sum(
                F.when(F.col("delivery_status") == "FAILED", 1)
                .otherwise(0)
            ).alias("failed_deliveries"),
            F.sum(
                F.when(
                    F.col("is_late") &
                    (F.col("delay_reason") == "VEHICLE_BREAKDOWN"),
                    1
                ).otherwise(0)
            ).alias("breakdown_delays"),
            F.round(
                F.sum("delay_minutes"), 2
            ).alias("total_delay_minutes"),
            F.round(
                F.sum("package_weight_kg"), 2
            ).alias("total_weight_kg"),
            F.round(
                F.avg("load_utilization"), 2
            ).alias("avg_load_utilization_percentage")
        )
        .withColumn(
            "on_time_rate_percentage",
            F.when(
                F.col("delivered_deliveries") > 0,
                F.round(
                    F.col("on_time_deliveries") /
                    F.col("delivered_deliveries") * 100,
                    2
                )
            ).otherwise(0)
        )
        .withColumn(
            "avg_delay_minutes",
            F.when(
                F.col("late_deliveries") > 0,
                F.round(
                    F.col("total_delay_minutes") /
                    F.col("late_deliveries"),
                    2
                )
            ).otherwise(0)
        )
    )
    return result
