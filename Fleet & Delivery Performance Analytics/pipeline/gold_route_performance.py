from pyspark import pipelines as dp
from pyspark.sql import functions as F

@dp.materialized_view(name="gold_route_performance")
def gold_route_performance():
    deliveries = spark.read.table("silver_deliveries")
    routes = spark.read.table("silver_routes")
    df = deliveries.join(
        routes.select(
            "route_id",
            "origin_hub_id",
            "origin_hub_name",
            "destination_city",
            "route_type",
            "distance_km"
        ),
        on="route_id",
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
            "transit_minutes",
            F.when(
                F.col("delivery_status") == "DELIVERED",
                (
                    F.unix_timestamp("actual_delivery_time") -
                    F.unix_timestamp("dispatch_time")
                ) / 60
            )
        )
        .withColumn(
            "origin_hub_id",
            F.coalesce(F.col("origin_hub_id"), F.lit("UNKNOWN"))
        )
        .withColumn(
            "origin_hub_name",
            F.coalesce(F.col("origin_hub_name"), F.lit("Unknown"))
        )
        .withColumn(
            "destination_city",
            F.coalesce(F.col("destination_city"), F.lit("Unknown"))
        )
        .withColumn(
            "route_type",
            F.coalesce(F.col("route_type"), F.lit("UNKNOWN"))
        )
    )

    result = (
        df
        .groupBy(
            "route_id",
            "origin_hub_id",
            "origin_hub_name",
            "destination_city",
            "route_type",
            "distance_km"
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
                F.sum("transit_minutes"), 2
            ).alias("total_transit_minutes")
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
        .withColumn(
            "failure_rate_percentage",
            F.when(
                (
                    F.col("delivered_deliveries") +
                    F.col("failed_deliveries")
                ) > 0,
                F.round(
                    F.col("failed_deliveries") /
                    (
                        F.col("delivered_deliveries") +
                        F.col("failed_deliveries")
                    ) * 100,
                    2
                )
            ).otherwise(0)
        )
    )
    return result
