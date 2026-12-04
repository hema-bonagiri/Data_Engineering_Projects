from pyspark import pipelines as dp
from pyspark.sql import functions as F

@dp.materialized_view(name="gold_driver_performance")
def gold_driver_performance():
    deliveries = spark.read.table("silver_deliveries")
    drivers = spark.read.table("silver_drivers")
    routes = spark.read.table("silver_routes")
    df = (
        deliveries
        .join(
            drivers.select(
                "driver_id",
                "driver_name",
                "hub_id",
                "hub_name",
                "experience_years"
            ),
            on="driver_id",
            how="left"
        )
        .join(
            routes.select(
                "route_id",
                "distance_km"
            ),
            on="route_id",
            how="left"
        )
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
            "driver_name",
            F.coalesce(F.col("driver_name"), F.lit("Unknown"))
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
            "driver_id",
            "driver_name",
            "hub_id",
            "hub_name",
            "experience_years"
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
            F.round(
                F.sum("delay_minutes"), 2
            ).alias("total_delay_minutes"),
            F.round(
                F.sum("distance_km"), 2
            ).alias("total_distance_km")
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
