
from pyspark import pipelines as dp
from pyspark.sql.functions import (
    col,
    concat_ws,
    when,
    array,
    trim
)

# Accepted order statuses
VALID_STATUSES = [
    "Delivered",
    "Shipped",
    "Processing",
    "Cancelled",
    "Returned"
]


# Validation rules

def apply_validation_rules(df):

    reasons = array(

        # R1: Missing or blank order ID
        when(
            col("order_id").isNull() |
            (trim(col("order_id")) == ""),
            "R1: Missing order_id"
        ),

        # R2: Invalid or missing order date
        when(
            col("order_date").isNull(),
            "R2: Invalid or missing order_date"
        ),

        # R3: Invalid quantity
        when(
            col("quantity").isNull() |
            (col("quantity") <= 0),
            "R3: Quantity must be > 0"
        ),

        # R4: Invalid unit price
        when(
            col("unit_price").isNull() |
            (col("unit_price") <= 0),
            "R4: Unit price must be > 0"
        ),

        # R5: Missing or blank required fields
        when(
            col("customer_id").isNull() |
            (trim(col("customer_id")) == "") |
            col("customer_name").isNull() |
            (trim(col("customer_name")) == "") |
            col("product_name").isNull() |
            (trim(col("product_name")) == "") |
            col("category").isNull() |
            (trim(col("category")) == "") |
            col("city").isNull() |
            (trim(col("city")) == "") |
            col("payment_mode").isNull() |
            (trim(col("payment_mode")) == ""),
            "R5: Missing required dimension field"
        ),

        # R6: Invalid order status
        when(
            col("order_status").isNull() |
            (~col("order_status").isin(*VALID_STATUSES)),
            "R6: Invalid order_status"
        )
    )

    return df.withColumn(
        "rejection_reason",
        concat_ws("; ", reasons)
    )


#------------------------
# Read and deduplicate

def read_and_prepare_orders():

    df = spark.readStream.table(
        "ecommerce_sdp.default.silver_orders_typed"
    )

    # Remove completely identical rows
    df = df.dropDuplicates()

    # Apply validation rules
    df = apply_validation_rules(df)

    return df


# -----------------------------
# TABLE 1: VALID SILVER ORDERS


@dp.table(
    name="silver_orders",
    comment="Validated and deduplicated e-commerce orders"
)
def silver_orders():

    df = read_and_prepare_orders()

    return (
        df
        .filter(col("rejection_reason") == "")
        .withColumn(
            "order_amount",
            (
                col("quantity").cast("DECIMAL(12,2)") *
                col("unit_price").cast("DECIMAL(12,2)")
            ).cast("DECIMAL(18,2)")
        )
        .drop("rejection_reason")
    )


# ------------------------------
# TABLE 2: REJECTED SILVER ORDERS


@dp.table(
    name="silver_orders_rejected",
    comment="Rejected records with validation failure reasons"
)
def silver_orders_rejected():

    df = read_and_prepare_orders()

    return df.filter(
        col("rejection_reason") != ""
    )
