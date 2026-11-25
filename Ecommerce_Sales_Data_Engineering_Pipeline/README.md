# 🛒 End-to-End E-Commerce Sales Data Engineering Pipeline (Medallion Architecture)

**Technologies:** Databricks | PySpark  | Lakeflow Spark Declarative Pipelines | Auto Loader | Delta Lake

## 📌 Project Overview

This project focuses on building an end-to-end E-Commerce Data Engineering Pipeline using Databricks and PySpark.

The project follows Medallion Architecture (Bronze → Silver → Gold) to process raw e-commerce data.

It includes data ingestion, cleaning, duplicate removal, validation, and transformation. The final Gold tables are used for sales analysis and business reporting.

## 🎯 Project Objectives

- Build a data pipeline using Databricks.
- Implement Bronze, Silver, and Gold layers.
- Read CSV files using Auto Loader.
- Clean and transform raw data.
- Remove duplicate records.
- Apply data quality checks.
- Create tables for business analysis.

## 🏗️ Architecture Overview

The project uses three layers to process the data.

| Layer     | Description                     |
| --------- | ------------------------------- |
| 🥉 Bronze | Stores raw data                 |
| 🥈 Silver | Cleans and validates data       |
| 🥇 Gold   | Creates business summary tables |

**Data Flow:**

CSV File → Bronze → Silver → Gold → Business Analysis

### Pipeline Architecture
The solution follows the Medallion Architecture, where raw data is progressively refined through three layers.
![Lakeflow Pipeline Graph](images/pipeline_graph.png)


## 🛠️ Technologies Used

| Technology                           | Purpose                  |
| ------------------------------------ | ------------------------ |
| Databricks Free Edition              | Data processing platform |
| Python                               | Programming              |
| PySpark                              | Data transformation      |
| Apache Spark                         | Data processing          |
| Lakeflow Spark Declarative Pipelines | Pipeline development     |
| Auto Loader                          | CSV data ingestion       |
| Delta Lake                           | Data storage             |
| Unity Catalog                        | Data management          |
| Databricks SQL                       | Data analysis            |
| GitHub                               | Project documentation    |

## 📚 Dataset Overview

- **Dataset:** E-Commerce Orders
- **File:** `ecommerce_orders.csv`
- **Format:** CSV
- **Total Records:** 2,000

The dataset contains customer, order, product, sales, payment, and order status information.

**Important Columns:** `order_id`, `order_date`, `customer_id`, `customer_name`, `city`, `product_name`, `category`, `quantity`, `unit_price`, `payment_mode`, `order_status`.

## 🥉 Bronze Layer – Data Ingestion

**File:** `bronze_orders_sdp.py`

**Output Table:** `bronze_orders_sdp`

The Bronze layer reads CSV data from a Unity Catalog Volume using Auto Loader.

Main operations:

- Read CSV files incrementally.
- Store original data.
- Capture source file name.
- Add ingestion timestamp.

## 🥈 Silver Layer – Data Cleaning and Validation

The Silver layer prepares clean data for analysis.

**Data Cleaning – `silver_orders_cleaned.py`**

- Remove unnecessary spaces.
- Standardize customer and product names.
- Clean city and category values.
- Standardize payment modes and order statuses.
- Remove duplicate records.

**Duplicate Handling**

| Description        | Records |
| ------------------ | ------: |
| Original Records   |   2,000 |
| Duplicates Removed |      20 |
| Remaining Records  |   1,980 |

**Data Validation – `silver_orders.py`**

Checks include:

- Missing order IDs and required fields.
- Invalid dates.
- Zero or negative quantities.
- Invalid unit prices.
- Unsupported order statuses.

Invalid records are stored separately in `silver_orders_rejected`.

**Data Type Conversion – `silver_orders_typed.py`**

Converts columns into suitable data types such as DATE, INTEGER, and DECIMAL.

## 🥇 Gold Layer – Business Aggregations

The Gold layer creates summary tables for business analysis.

| Python File                | Purpose                  |
| -------------------------- | ------------------------ |
| `gold_order_summary.py`    | Overall order analysis   |
| `gold_sales_summary.py`    | Sales summary            |
| `gold_category_sales.py`   | Category-wise sales      |
| `gold_city_sales.py`       | City-wise sales          |
| `gold_product_sales.py`    | Product-wise sales       |
| `gold_payment_analysis.py` | Payment analysis         |
| `gold_delivered_orders.py` | Delivered order analysis |

These tables help understand sales performance, popular products, category performance, city-wise sales, and payment preferences.

## 📊 Dashboard and Business Analysis

The project includes dashboard visualizations for analyzing e-commerce performance.

### 📈 KPI Overview

![KPI Dashboard](images/KPI.png)


### 💰 Sales Analysis

![Sales Analysis](images/Sales_Analysis.png)

Shows sales trends and city-wise sales performance.

### 🛍️ Product Analysis

![Product Analysis](images/Product_Analysis.png)

Helps identify top-performing products and category-wise performance.

### 💳 Payment Analysis and Order Lifecycle

![Payment Analysis and Order Lifecycle](images/Payment_Analysis_and_Order_Lifecycle.png)

Shows payment preferences and order status distribution.

## 📁 Project Folder Structure

```text
Ecommerce_Sales_Data_Engineering_Pipeline/
│
├── README.md
│
├── Pipeline/
│   ├── bronze_orders_sdp.py
│   ├── gold_category_sales.py
│   ├── gold_city_sales.py
│   ├── gold_delivered_orders.py
│   ├── gold_order_summary.py
│   ├── gold_payment_analysis.py
│   ├── gold_product_sales.py
│   ├── gold_sales_summary.py
│   ├── silver_orders.py
│   ├── silver_orders_cleaned.py
│   └── silver_orders_typed.py
│
├── data/
│   └── ecommerce_orders.csv
│
├── docs/
│   └── Ecommerce_Sales_Data_Pipeline_Documentation.pdf
│
└── images/
    ├── KPI.png
    ├── Payment_Analysis_and_Order_Lifecycle.png
    ├── Product_Analysis.png
    ├── Sales_Analysis.png
    └── pipeline_graph.png
```

## 🚀 How to Run the Project   

1. Upload the CSV dataset to a Unity Catalog Volume.
2. Import Python files into Databricks.
3. Create a Lakeflow Spark Declarative Pipeline.
4. Configure the catalog, schema, and source path.
5. Run the pipeline.
6. Check the Bronze, Silver, and Gold tables.
7. Use SQL queries to analyze the processed data.
8. Explore the dashboard

## ✅ Data Quality Checks

- Duplicate record removal.
- Missing value checks.
- Date and numeric validation.
- Order status validation.
- Separation of invalid records.
- Verification of Gold summary tables.

**Record Reconciliation:** 2,000 − 20 duplicates = 1,980 records after deduplication.

## 💡 Key Learning Outcomes

- Working with Databricks and PySpark.
- Understanding Medallion Architecture.
- Using Auto Loader for data ingestion.
- Cleaning and transforming data.
- Handling duplicates and invalid records.
- Creating analytical tables.
- Performing business-level data analysis.

## 🔭 Future Enhancements

- Add more data quality checks.
- Implement pipeline monitoring.
- Add customer analysis.
- Expand business KPI reporting.
- Introduce automated testing.

## 🏁 Conclusion

This project provided hands-on experience in building an end-to-end data engineering pipeline using Databricks.

It helped me understand how raw data is ingested, cleaned, validated, and transformed into useful datasets using Bronze, Silver, and Gold layers.

The project strengthened my practical knowledge of PySpark, Lakeflow Spark Declarative Pipelines, and data engineering concepts.

