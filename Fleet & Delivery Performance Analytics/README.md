# 🚚 Fleet & Delivery Performance Analytics

### End-to-End Data Engineering Project using Databricks

## 📌 Project Overview

A courier company delivers parcels from three hubs located in Delhi, Mumbai, and Bengaluru. It uses bikes, vans, and trucks to handle deliveries across city and intercity routes. Information about drivers, vehicles, routes, and deliveries is maintained in four separate CSV files.

The company faces challenges in tracking delayed routes, monitoring driver performance, and identifying vehicle-related delivery issues. Manually combining data from different files also makes it difficult to generate reliable performance reports.

To address these challenges, this project builds an automated end-to-end data pipeline using Databricks. It follows the Medallion Architecture (Bronze, Silver, and Gold) to ingest raw data, clean and validate records, and transform the data into business-ready analytical tables. The pipeline is developed using Lakeflow Spark Declarative Pipelines and orchestrated through Databricks Workflows. Finally, the processed data is presented through an interactive Databricks AI/BI Dashboard to analyze delivery and fleet performance.

## 🎯 Business Objectives

- Analyze overall delivery performance and on-time delivery rates.
- Identify routes with frequent delivery delays.
- Evaluate driver performance and experience.
- Analyze vehicle breakdowns and fleet utilization.
- Identify major reasons for delivery delays.
- Improve data quality through validation and rejection handling.

## 🛠️ Technologies Used

- **Platform:** Databricks
- **Programming:** Python, PySpark
- **Storage:** Delta Lake
- **Data Ingestion:** Databricks Auto Loader
- **Data Engineering:** Lakeflow Spark Declarative Pipelines (SDP)
- **Architecture:** Medallion Architecture (Bronze, Silver, Gold)
- **Orchestration:** Databricks Workflows
- **Visualization:** Databricks AI/BI Dashboard

## 📂 Dataset Description

The project uses four CSV files containing synthetic logistics data from January to June 2026.

| Dataset | Records | Description |
|---|---:|---|
| drivers.csv | 47 | Driver information |
| vehicles.csv | 38 | Fleet and vehicle details |
| routes.csv | 25 | Delivery route information |
| deliveries.csv | 4,440 | Delivery transaction records |

## 📁 Project Structure

The project is organized into separate folders for source data, documentation, dashboard images, and pipeline scripts.

```text
Fleet & Delivery Performance Analytics/
│
├── data/
│   ├── deliveries.csv
│   ├── drivers.csv
│   ├── routes.csv
│   └── vehicles.csv
│
├── doc/
│   └── Logistics_Fleet_Delivery_Project_With_Code.pdf
│
├── images/
│   ├── Delivery_Overview.png
│   ├── Pipeline_Graph.png
│   ├── Routes_and_Drivers.png
│   └── vehicles_and_fleet.png
│
├── pipeline/
│   ├── bronze_logistics.py
│   ├── silver_logistics.py
│   ├── gold_delivery_performance.py
│   ├── gold_driver_performance.py
│   ├── gold_route_performance.py
│   └── gold_vehicle_performance.py
│
└── README.md
```

**Folder Description:**

- **data/** – Contains the four source CSV files.
- **doc/** – Contains the detailed project documentation.
- **images/** – Stores the pipeline graph and dashboard screenshots.
- **pipeline/** – Contains Python scripts for Bronze ingestion, Silver cleansing and validation, and Gold analytics tables.
- **README.md** – Provides project information, architecture, implementation details, and results.

## 🏗️ Solution Architecture

The project follows the **Medallion Architecture**, consisting of three layers: Bronze, Silver, and Gold.

The four CSV source files are uploaded to a Databricks Volume. Auto Loader ingests the source data into the Bronze layer. The Silver layer cleans and validates the records, separating valid and rejected data. The Gold layer transforms valid records into analytical tables for delivery and fleet performance reporting.

Lakeflow Spark Declarative Pipelines manages the data transformations, Databricks Workflows orchestrates execution, and the AI/BI Dashboard presents the final results.

![Solution Architecture](images/Solution_Architecture.png)

## ⚙️ Data Engineering Architecture – Medallion Layers

The pipeline follows three layers to progressively improve data quality and prepare the data for analysis.

### 1. Bronze Layer – Raw Data Ingestion

- Ingested four CSV files using Databricks Auto Loader.
- Preserved original source records without applying transformations.
- Maintained source columns as strings.
- Added `ingestion_timestamp` and `source_file_name`.
- Stored the ingested data as Delta streaming tables.

**Bronze Tables:**

- `bronze_drivers`
- `bronze_vehicles`
- `bronze_routes`
- `bronze_deliveries`

### 2. Silver Layer – Data Cleaning & Validation

- Removed unwanted spaces and standardized text values.
- Converted dates, timestamps, and numerical columns into appropriate data types.
- Identified duplicate records and missing values.
- Applied validation rules to maintain data quality.
- Separated valid and rejected records.
- Captured rejection reasons for invalid records.

**Valid Tables:**

- `silver_drivers`
- `silver_vehicles`
- `silver_routes`
- `silver_deliveries`

**Rejected Tables:**

- `silver_drivers_rejected`
- `silver_vehicles_rejected`
- `silver_routes_rejected`
- `silver_deliveries_rejected`

### 3. Gold Layer – Business Analytics

Created four analytical tables to generate meaningful business insights.

- **gold_delivery_performance:** Analyzed total deliveries, on-time deliveries, late deliveries, delay reasons, and average delay.
- **gold_route_performance:** Evaluated route-wise delivery performance, delays, and failures.
- **gold_driver_performance:** Analyzed driver efficiency, delivery performance, and on-time rates.
- **gold_vehicle_performance:** Evaluated vehicle performance, breakdown delays, and load utilization.

## ⚙️ Pipeline Implementation

The data pipeline is developed using PySpark and Lakeflow Spark Declarative Pipelines. Separate Python scripts are maintained for the Bronze, Silver, and Gold transformations.

### Pipeline Scripts

| Python File | Responsibility |
|---|---|
| `bronze_logistics.py` | Ingests four CSV files into Bronze tables |
| `silver_logistics.py` | Cleans, standardizes, validates, and separates valid and rejected records |
| `gold_delivery_performance.py` | Creates delivery performance analytics |
| `gold_driver_performance.py` | Creates driver performance analytics |
| `gold_route_performance.py` | Creates route performance analytics |
| `gold_vehicle_performance.py` | Creates vehicle performance analytics |

### Pipeline Execution Flow

1. Uploaded the four source CSV files to a Databricks Volume.
2. Ingested the raw data into Bronze tables using Auto Loader.
3. Cleaned and validated the data in Silver.
4. Separated valid and rejected records.
5. Generated four Gold analytics tables.
6. Used Lakeflow Spark Declarative Pipelines to manage dataset dependencies and execution.

### Pipeline Dependency Graph

The following image shows the pipeline graph and the dependencies between the Bronze, Silver, and Gold datasets.

![Lakeflow Spark Declarative Pipeline Graph](images/Pipeline_Graph.png)

## 🔄 Pipeline Orchestration – Databricks Workflows

Databricks Workflows is used to orchestrate pipeline execution.

The workflow includes:

- **Pipeline Execution:** Runs the Lakeflow Spark Declarative Pipeline.
- **Data Validation:** Runs validation checks after successful pipeline execution.
- **Execution Confirmation:** Confirms successful completion of pipeline and validation tasks.

## 📊 Dashboard Development

Developed a three-page interactive **Fleet & Delivery Performance Dashboard** using Databricks AI/BI.

### Page 1: Delivery Overview

![Delivery Overview Dashboard](images/Delivery_Overview.png)

**Key Performance Indicators:**

- Total Deliveries: 4.29K
- On-Time Rate: 74.8%
- Late Deliveries: 1.05K
- Average Delay: 231.3 minutes

**Visualizations:**

- Daily On-Time Rate Trend
- Late Deliveries by Hub
- Delay Reasons
- On-Time Rate by Route Type

### Page 2: Routes and Drivers

![Routes and Drivers Dashboard](images/Routes_and_Drivers.png)

**Key Performance Indicators:**

- Total Routes: 24
- Lowest Route On-Time Rate: 32.3%
- Total Drivers: 40
- Drivers Below 70% On-Time Rate: 9

**Visualizations:**

- On-Time Rate by Route
- Average Delay by Route
- Driver Ranking by On-Time Rate
- On-Time Rate by Driver Experience

### Page 3: Vehicles and Fleet

![Vehicles and Fleet Dashboard](images/vehicles_and_fleet.png)

**Key Performance Indicators:**

- Total Vehicles: 32
- Breakdown Delays: 207
- On-Time Rate: 74.8%
- Average Load Utilization: 42.1%

**Visualizations:**

- On-Time Rate by Vehicle Type
- Breakdown Delays by Vehicle
- Load Utilization by Vehicle
- Late Deliveries by Vehicle Type

## 💡 Key Insights

- Overall on-time delivery performance was 74.8%.
- Approximately 1.05K deliveries were identified as late.
- Mumbai recorded the highest number of late deliveries among the hubs.
- Traffic was the leading recorded reason for delivery delays.
- Nine drivers had an on-time delivery rate below 70%.
- Average vehicle load utilization was 42.1%.
- Van deliveries recorded the highest late delivery volume among vehicle types.

## 📌 Conclusion

This project provided hands-on experience in building an end-to-end data engineering solution using Databricks.

By implementing Medallion Architecture, data quality validation, automated pipeline processing, and interactive dashboards, the project transforms raw logistics data into meaningful operational insights.

It demonstrates how data engineering and analytics can help businesses monitor delivery performance, evaluate driver efficiency, and improve fleet management.

## 👨‍💻 Author

**Hema Bonagiri**

Data Analytics | Data Engineering | Python | SQL | PySpark | Databricks
