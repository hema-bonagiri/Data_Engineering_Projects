# 🏭 Manufacturing Production & Quality Analytics

## Project Overview

An end-to-end Data Engineering and Analytics project built using **Databricks, PySpark, SQL, and Lakeflow Spark Declarative Pipelines**.

This project follows **Medallion Architecture (Bronze → Silver → Gold)** to transform raw manufacturing data into clean, reliable, and business-ready datasets.

The solution helps analyze production output, machine performance, product quality, and downtime through an automated data pipeline and interactive Databricks AI/BI Dashboard.

## 🎯 Project Objectives

- Monitor production output and compare actual vs. ideal production.
- Analyze machine performance and downtime.
- Track product quality and defect rates.
- Identify major downtime reasons.
- Compare production across factories, products, and production lines.
- Build reliable datasets for manufacturing analytics.

## 🏗️ Solution Architecture

![Solution  Architecture](images/Solution_Architecture.png)

The project uses Medallion Architecture with three layers.

### 1. Bronze Layer – Raw Data Ingestion

Ingested four CSV files using **Databricks Auto Loader (`cloudFiles`)**.

- Machines
- Production
- Quality Inspections
- Machine Downtime

Raw data is stored in Delta tables along with source file and ingestion timestamp information.

### 2. Silver Layer – Data Cleaning and Validation

Cleaned and standardized the Bronze data using PySpark.

- Removed unnecessary spaces and standardized text values.
- Converted columns into appropriate data types.
- Checked missing identifiers and duplicate records.
- Validated production quantities, timestamps, and durations.
- Checked inspection quantities.
- Separated valid and rejected records with validation reasons.

### 3. Gold Layer – Business Aggregations

Created four Gold materialized views for business analysis.

| Gold Table | Purpose |
|---|---|
| `gold_daily_production` | Daily production and factory-wise output analysis. |
| `gold_machine_performance` | Machine production and performance analysis. |
| `gold_quality_analysis` | Product quality and defect analysis. |
| `gold_downtime_analysis` | Machine downtime and downtime reason analysis. |

**Data Flow:**

`CSV Files → Auto Loader → Bronze → Silver → Gold → Dashboard`

## ⚙️ Data Engineering Pipeline

Implemented a data pipeline using **Lakeflow Spark Declarative Pipelines** to process manufacturing data.

**Pipeline Components:**
- Four Bronze streaming tables.
- Silver tables for valid and rejected records.
- Four Gold materialized views.
- Incremental pipeline processing.

## ✅ Data Quality and Reconciliation

Applied data quality checks to improve data reliability.

- Duplicate record identification.
- Mandatory field validation.
- Data type and timestamp validation.
- Negative quantity and duration checks.
- Inspection quantity validation.

**Reconciliation:**

`Bronze Records = Valid Silver Records + Rejected Silver Records`

Also compared production, quality, and downtime totals between Silver and Gold to verify the accuracy of aggregations.


## 📊 Databricks AI/BI Dashboard

Developed an interactive **Manufacturing Production & Quality Analytics Dashboard** using Gold datasets.

The dashboard contains three pages.

### 1. Production Overview

![Production Overview](images/Production_Overview.png)

**KPIs:**
- Total Units Produced
- Total Ideal Units
- Output vs. Ideal %
- Total Production Runs

**Visualizations:**
- Daily Production Trend
- Factory-wise Production
- Product-wise Production
- Product Category-wise Production

Helps compare production output across factories, products, and categories and monitor daily production trends.

### 2. Machine Performance

![Machine Performance](images/Machine_Performance.png)

**KPIs:**
- Total Machines
- Total Units Produced
- Total Run Minutes
- Total Downtime Minutes

**Visualizations:**
- Machine-wise Production
- Machine Performance %
- Production Line Performance
- Machine-wise Downtime

Helps compare machine performance, understand production-line efficiency, and identify machines with higher downtime.

### 3. Quality & Downtime

![Quality & Downtime](images/Quality_and_Downtime.png)

**KPIs:**
- Total Inspected Units
- Total Defective Units
- Total Good Units
- Defect Rate %

**Visualizations:**
- Defects by Product
- Defect Type Distribution
- Downtime by Reason
- Machine-wise Downtime

Helps monitor product quality, identify common defect types, and understand the major reasons for machine downtime.

## 🛠️ Technologies Used

- Databricks
- PySpark
- Lakeflow Spark Declarative Pipelines
- Databricks Auto Loader
- Delta Lake
- Unity Catalog
- Databricks Workflows
- Databricks AI/BI Dashboards
- Medallion Architecture

## 📚 Key Learnings

- Implementing Medallion Architecture.
- Ingesting data using Databricks Auto Loader.
- Cleaning and validating data using PySpark.
- Building streaming tables and materialized views.
- Creating analytical datasets using SQL and PySpark.
- Implementing data quality and reconciliation checks.
- Orchestrating pipeline execution using Databricks Workflows.
- Developing interactive manufacturing dashboards.

## 📂 Project Structure

```text
Manufacturing_Production_and_Quality_Analytics/
│
├── data/
│   ├── machine_downtime.csv
│   ├── machines.csv
│   ├── production.csv
│   └── quality_inspections.csv
│
├── docs/
│   └── Manufacturing_Analytics.pdf
│
├── Pipeline/
│   ├── Bronze_manufacturing.py
│   ├── Silver_manufacturing.py
│   ├── gold_daily_production.py
│   ├── gold_downtime_analysis.py
│   ├── gold_machine_performance.py
│   └── gold_quality_analysis.py
│
├── images/
│   ├── Machine_Performance.png
│   ├── Pipeline_Graph.png
│   ├── Production_Overview.png
|   ├── Solution_Architecture.png     
│   └── Quality_and_Downtime.png
│
└── README.md
```

## Author

- Hema Bonagiri
- Aspiring Data Analyst | Data Engineering Enthusiast

