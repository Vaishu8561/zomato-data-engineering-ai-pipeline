# ❄️ Snowflake Data Warehouse

### Zomato Data Engineering & AI Analytics Pipeline

## 1. Overview

Snowflake serves as the centralized cloud data warehouse for the Zomato Data Engineering & AI Pipeline.

It is responsible for storing, managing, and processing large-scale Zomato datasets while providing a scalable foundation for data transformation and business analytics.

The project uses Snowflake with AWS S3 and dbt to build a structured data warehouse following a layered architecture.

## 2. Data Warehouse Architecture

**Database:** `ZOMATO`  
**Virtual Warehouse:** `ZOMATO_WH`  
**Role:** `DBT_ROLE`

### Schema Organization

| Schema | Layer | Description |
|---|---|---|
| BRONZE | Bronze | Initial data storage |
| RAW | Raw | Source data loaded from AWS S3 |
| STAGING | Silver | Cleaned and standardized datasets |
| MARTS | Gold | Business-ready analytical models |
| SNAPSHOTS | Historical | Historical data tracking using dbt snapshots (SCD Type 2) |

### Data Flow

```text
             AWS S3
                |
                v
       Snowflake Storage
          Integration
                |
                v
        External Stage
                |
                v
           RAW Layer
                |
                v
       STAGING Layer (dbt)
                |
                v
          MARTS Layer
                |
                v
       Business Analytics
                |
                v
       AI-Powered Insights
```

## 3. Snowflake Implementation

The following Snowflake capabilities are used in the project:

- **Database Management:** Organized project data using dedicated databases and schemas.
- **Virtual Warehouse:** Used `XSMALL` compute warehouse for SQL execution.
- **Storage Integration:** Established secure connectivity between AWS S3 and Snowflake.
- **External Stage:** Accessed source CSV files stored in Amazon S3.
- **File Format:** Configured CSV file formats for structured data ingestion.
- **COPY INTO:** Loaded source data from external stages into Snowflake tables.
- **Role-Based Access Control (RBAC):** Managed database access using roles and privileges.
- **Incremental Processing:** Supported incremental data transformations through dbt.

## 4. Data Ingestion

Source datasets are stored in Amazon S3 and loaded into Snowflake using external stages.

### Source Datasets

- Customers / Users
- Restaurants
- Food Items
- Menu
- Orders
- Order Items
- Reviews

### Data Loading Workflow

1. Store source CSV files in Amazon S3.
2. Configure Snowflake storage integration.
3. Create an external stage pointing to the S3 location.
4. Define the CSV file format.
5. Execute `COPY INTO` commands.
6. Load source records into Snowflake RAW tables.

## 5. Transformation with dbt

dbt is integrated with Snowflake to transform raw datasets into analytics-ready models.

### Staging Models

The staging layer performs:

- Data type conversion
- Column standardization
- Data cleaning
- NULL handling
- Source data preparation

### Dimension Models

The MARTS layer contains dimension tables:

- `DIM_CUSTOMER`
- `DIM_RESTAURANTS`
- `DIM_FOOD`
- `DIM_DATE`

### Fact Models

Transactional data is organized into:

- `FCT_ORDERS`
- `FACT_ORDER_ITEMS`

### Analytical Mart Models

Business-level analytical models include:

- `MART_DAILY_CITY_REVENUE`
- `MART_DELIVERY_SLA`
- `MART_RESTAURANTS_PERFORMANCE`
- `MART_REVIEW_INSIGHTS`

These models support reporting and analytical queries.

## 6. Business Analytics

The Snowflake warehouse enables business analysis across multiple operational areas.

| Business Area | Analytical Insights |
|---|---|
| Revenue Analytics | City-wise revenue and GMV |
| Order Analytics | Total orders and order status |
| Customer Analytics | Customer behavior and segmentation |
| Restaurant Analytics | Restaurant performance |
| Delivery Analytics | Delivery time and SLA monitoring |
| Review Analytics | Customer sentiment and review insights |

## 7. Data Quality and Historical Tracking

Data reliability is maintained through dbt testing and historical tracking.

**Data Quality:**
- Unique key validation
- NOT NULL validation
- Referential integrity using relationship tests
- Accepted value validation

**Historical Tracking:**

dbt snapshots are used to maintain historical changes using Slowly Changing Dimension Type 2 (SCD Type 2).

## 8. Security and Access Management

Security practices implemented in the project:

- Credentials managed through environment variables.
- Snowflake connection details excluded from Git.
- AWS S3 access managed through Snowflake Storage Integration.
- Role-based access management.
- Sensitive credentials are not stored in SQL scripts or public repositories.

## 9. Technology Stack

| Technology | Purpose |
|---|---|
| Snowflake | Cloud Data Warehouse |
| AWS S3 | Raw Data Storage |
| SQL | Data Definition and Querying |
| dbt | Data Transformation and Testing |
| Apache Airflow | Pipeline Orchestration |
| Docker | Containerization |
| Ollama | Local LLM-powered Review Enrichment |
| Streamlit | AI-powered Text-to-SQL Interface |

## 10. Repository Structure

```text
snowflake/
│
├── README.md
│
├── setup/
│   └── 01_database_warehouse_schema.sql
│
├── storage_integration/
│   └── 02_storage_integration.sql
│
├── stages/
│   └── 03_external_stage.sql
│
├── data_loading/
│   └── 04_copy_into.sql
│
└── analytics/
    └── 05_analytics.sql
```

## 11. Project Outcome

This implementation demonstrates how Snowflake can be integrated with AWS S3, dbt, and Apache Airflow to develop an end-to-end analytical data warehouse.

It provides a structured foundation for scalable data ingestion, transformation, data quality validation, and business intelligence.

---

**Project:** Zomato Data Engineering & AI Analytics Pipeline  
**Primary Platform:** Snowflake  
**Architecture:** Cloud-based ELT Data Warehouse
