
# ☁️ AWS – Cloud Storage & Data Integration

### Zomato Data Engineering & AI Analytics Pipeline

## 1. Overview

Amazon Web Services (AWS) is used in this project to provide scalable cloud storage for the Zomato data engineering pipeline.

Amazon S3 acts as the centralized storage layer for raw datasets before they are ingested into Snowflake for further processing and analytics.

AWS S3 and Snowflake are integrated to establish an automated and scalable data ingestion workflow.

## 2. AWS Services Used

| AWS Service | Purpose |
|---|---|
| Amazon S3 | Cloud storage for raw Zomato datasets |
| IAM | Access management and permissions |
| S3 Bucket | Stores source CSV files |
| Snowflake Storage Integration | Secure connectivity between S3 and Snowflake |

## 3. Amazon S3 Storage Architecture

**S3 Bucket:** `yt-zomato-pipline-dl-vaishnavi`

**Storage Path:** `s3://yt-zomato-pipline-dl-vaishnavi/raw/`

### S3 Folder Structure

```text
Amazon S3
    |
    └── zomato-pipline-dl-vaishnavi/
            |
            └── raw/
                 |
                 ├── country/
                 ├── users/
                 ├── restaurants/
                 ├── orders/
                 ├── order_items/
                 ├── menu/
                 └── reviews/
```

The raw folder contains source datasets in CSV format.

## 4. Data Storage Workflow

```text
       Zomato Source Datasets
                 |
                 v
           Amazon S3
           (Raw Layer)
                 |
                 v
       Snowflake Storage
           Integration
                 |
                 v
         Snowflake Stage
                 |
                 v
          RAW Tables
                 |
                 v
        dbt Transformations
```

## 5. AWS S3 Integration with Snowflake

Snowflake accesses the Amazon S3 bucket through a Storage Integration.

### Integration Process

1. Create an S3 bucket.
2. Upload raw Zomato datasets.
3. Configure AWS IAM permissions.
4. Create a Snowflake Storage Integration.
5. Configure the trusted AWS IAM role relationship.
6. Create an external stage in Snowflake.
7. Access S3 files through the external stage.
8. Load source data using `COPY INTO`.

**Storage Integration Name:** `ZOMATO_S3_INT`

## 6. Data Organization

The following datasets are stored in Amazon S3:

| Dataset | Description |
|---|---|
| Users | Customer information |
| Restaurants | Restaurant details |
| Food | Food-related information |
| Menu | Restaurant menu information |
| Orders | Order transactions |
| Order Items | Individual order details |
| Reviews | Customer feedback and ratings |

## 7. Security and Access Management

Security is maintained through AWS IAM and Snowflake Storage Integration.

- IAM roles manage access permissions.
- Bucket access is restricted through IAM policies.
- Snowflake uses Storage Integration instead of hardcoded AWS credentials.
- Sensitive credentials are excluded from GitHub.
- Access permissions follow the principle of least privilege.

## 8. Repository Structure

```text
aws/
│
├── README.md
│
├── s3/
│   └── README.md
│
├── iam/
│   └── README.md
│
└── documentation/
    └── README.md
```

## 9. Technology Stack

- Amazon Web Services (AWS)
- Amazon S3
- AWS IAM
- Snowflake Storage Integration
- Snowflake External Stage
- SQL

## 10. Project Outcome

Amazon S3 provides a centralized cloud storage layer for the Zomato datasets.

Its integration with Snowflake enables structured data ingestion and supports the downstream ELT workflow using dbt and Apache Airflow.

---

**Project:** Zomato Data Engineering & AI Analytics Pipeline  
**Cloud Platform:** AWS  
**Primary Service:** Amazon S3  
**Integration:** AWS S3 + Snowflake
