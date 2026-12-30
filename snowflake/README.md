
# ❄️ Snowflake – Data Warehouse

This folder contains the Snowflake data warehouse configuration and SQL scripts used in the Zomato Data Engineering & AI Pipeline project.

## 1. Overview

Snowflake is used as the central cloud data warehouse to store, process, and analyze Zomato's large-scale datasets.

It manages raw data ingestion, structured transformations, and analytical data models.

## 2. Database Architecture

**Database:** `ZOMATO`

**Warehouse:** `ZOMATO_WH`

**Role:** `DBT_ROLE`

### Schema Structure

| Schema | Purpose |
|---|---|
| BRONZE | Initial data storage |
| RAW | Raw data ingestion from AWS S3 |
| STAGING | Cleaned and transformed data |
| MARTS | Business-ready analytical tables |
| SNAPSHOTS | Historical data tracking using SCD Type 2 |

## 3. Data Warehouse Workflow

```text
AWS S3
   |
   v
Snowflake External Stage
   |
   v
RAW Schema
   |
   v
STAGING Schema (dbt)
   |
   v
MARTS Schema (dbt)
   |
   v
Business Analytics
```

## 4. Snowflake Features Used

- Database and Warehouse Management
- Schema Management
- Storage Integration
- External Stages
- CSV File Format
- COPY INTO for Data Loading
- SQL Transformations
- Role-Based Access Control (RBAC)
- Incremental Data Processing

## 5. Project SQL Components

| Component | Description |
|---|---|
| Setup | Database, warehouse and schema creation |
| Storage Integration | Secure AWS S3 connectivity |
| External Stage | Accessing files stored in S3 |
| Data Loading | Loading raw CSV files into Snowflake |
| Analytics | SQL queries for business insights |

## 6. Integration with dbt

dbt connects to Snowflake to transform raw datasets into analytics-ready models.

- Staging models clean and standardize data.
- Dimension models store descriptive business information.
- Fact models store transactional information.
- Mart models provide business-level analytics.
- Incremental models process new and updated records.

## 7. Business Use Cases

The Snowflake warehouse supports:

- City-wise revenue analysis
- Restaurant performance analysis
- Order and cancellation analysis
- Customer analytics
- Delivery performance monitoring
- Food and cuisine analytics
- Customer review insights

## 8. Security

- Credentials are stored in environment variables.
- Snowflake passwords and access keys are not committed to GitHub.
- AWS access is managed through storage integration and IAM permissions.

## 9. Technologies

- Snowflake
- SQL
- AWS S3
- dbt
- Apache Airflow
