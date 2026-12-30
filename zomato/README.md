# Zomato Data Engineering & AI Analytics Pipeline

**An end-to-end data engineering project that transforms large-scale food delivery datasets into structured, analytics-ready data and AI-powered business insights.**

This project implements a cloud-based batch data pipeline using **Amazon S3, Snowflake, dbt, Apache Airflow, and Docker**. It integrates locally hosted Large Language Models (LLMs) through Ollama for customer review enrichment and natural-language-to-SQL analytics.

The pipeline covers the complete data engineering lifecycle, from raw data ingestion and warehouse modelling to workflow orchestration and AI-powered analytics.

---

## Project Overview

Food delivery platforms generate large volumes of transactional and unstructured data, including customer information, restaurant details, food items, orders, and customer reviews.

This project builds a centralized data engineering pipeline to integrate these datasets, transform raw records into structured analytical models, and make business information accessible through SQL and AI-powered applications.

### Key Features

- Cloud-based raw data storage using Amazon S3.
- Secure S3-to-Snowflake connectivity through Storage Integration.
- Snowflake data warehouse with layered schemas.
- SQL-based transformations using dbt.
- Dimensional modelling with fact and dimension tables.
- Incremental processing using the MERGE strategy.
- Historical data tracking using dbt snapshots.
- Data quality validation through dbt tests.
- Workflow orchestration using Apache Airflow.
- Containerized execution using Docker.
- AI-powered customer review enrichment using Ollama.
- Natural-language-to-SQL analytics using Streamlit.
- Semantic review retrieval using text embeddings.

---

## System Architecture

![Zomato Data Engineering Architecture](docs/architecture/data_pipeline_architecture.png)

*Figure 1: End-to-End Data Engineering Architecture*

### Architecture Flow

```text
                SOURCE DATASETS
                       |
                       v
                 Amazon S3
                  Raw Storage
                       |
                       v
                  Snowflake
                   RAW Layer
                       |
                       v
                      dbt
                STAGING Layer
                       |
                       v
                      dbt
                 MARTS Layer
                       |
                       v
              ANALYTICS-READY DATA
                       |
              +--------+--------+
              |                 |
              v                 v
        AI Enrichment       Streamlit
          (Ollama)         Applications
              |                 |
              v                 v
       Review Insights     Text-to-SQL
       
          Apache Airflow
       Workflow Orchestration

              Docker
       Execution Environment
```

Apache Airflow coordinates the pipeline tasks, while Docker provides the execution environment for the orchestration services.

---

## Technology Stack

| Category | Technology | Purpose |
|---|---|---|
| Programming | Python | Data processing and AI integration |
| Query Language | SQL | Data transformation and analytics |
| Cloud Storage | Amazon S3 | Raw dataset storage |
| Data Warehouse | Snowflake | Centralized analytical storage |
| Transformation | dbt Core | Data cleaning, modelling, and testing |
| Orchestration | Apache Airflow 3 | Pipeline scheduling and execution |
| Containerization | Docker Compose | Service management |
| Metadata Storage | PostgreSQL | Airflow metadata database |
| Local LLM Runtime | Ollama | Local model execution |
| Language Model | Qwen 2.5 3B | Review enrichment and SQL generation |
| Embedding Model | Nomic Embed Text | Text embeddings |
| Application Framework | Streamlit | Interactive AI analytics |
| Version Control | Git and GitHub | Source code management |

---

## Dataset Description

The project uses Zomato-related datasets representing different business entities.

| Dataset | Approximate Records |
|---|---:|
| Food | 371,561 |
| Menu | 1,179,936 |
| Order Items | 22,998,179 |
| Orders | 10,000,000 |
| Restaurants | 148,541 |
| Reviews | 300,000 |
| Users | 100,000 |

### Dataset Categories

- **Users:** Customer-related information.
- **Restaurants:** Restaurant details and attributes.
- **Food:** Food item information.
- **Menu:** Restaurant menu information.
- **Orders:** Order-level transactional records.
- **Order Items:** Individual items associated with orders.
- **Reviews:** Customer feedback and ratings.

The source datasets contain millions of transactional records, making the project suitable for demonstrating data ingestion, warehouse design, and scalable analytical transformations.

*Record counts represent the source datasets and may differ from the final warehouse counts after processing.*

---

## End-to-End Data Pipeline

### 1. Data Storage – Amazon S3

The source CSV datasets are uploaded to an Amazon S3 bucket, which acts as the raw data storage layer.

The files are organized under the `raw/` directory.

Example structure:

```text
s3://<bucket-name>/
│
└── raw/
    ├── country/
    ├── users/
    ├── restaurants/
    ├── food/
    ├── menu/
    ├── orders/
    ├── order_items/
    └── reviews/
```

S3 provides centralized storage for the source datasets before they are loaded into Snowflake.

### 2. Data Ingestion – Snowflake

Snowflake is configured to access Amazon S3 through a Storage Integration.

The integration establishes secure connectivity between Snowflake and the AWS bucket without requiring AWS access keys to be embedded in SQL scripts.

**Main Snowflake components:**

| Component | Name |
|---|---|
| Database | `ZOMATO` |
| Virtual Warehouse | `ZOMATO_WH` |
| Storage Integration | `ZOMATO_S3_INT` |
| External Stage | `@ZOMATO.RAW.ZOMATO_RAW_STAGE` |
| File Format | `CSV_FMT` |
| Execution Role | `DBT_ROLE` |

The external stage references the S3 raw-data location. CSV file format settings define how Snowflake reads the source files.

The raw datasets are loaded into Snowflake for downstream transformation.

### 3. Data Transformation – dbt

dbt manages SQL-based transformations and organizes the warehouse into staging and analytical models.

The transformation process includes:

- Column selection and renaming.
- Data type standardization.
- Data cleaning and normalization.
- Handling missing values.
- Joining related datasets.
- Creating fact and dimension models.
- Applying data quality tests.

### 4. AI Enrichment – Ollama

Customer review text is processed using a locally hosted Qwen 2.5 3B model.

The model extracts sentiment, topic, sentiment score, and key issues from unstructured review text.

The enriched records are stored in Snowflake for analytical use.

### 5. Analytics – Streamlit

The Streamlit application provides a natural-language interface for querying supported Snowflake analytical models.

Users can ask business questions in plain English and receive SQL-based analytical results.

---

## Snowflake Data Warehouse

Snowflake acts as the central cloud data warehouse for the project.

The `ZOMATO` database is organized into multiple schemas to separate ingestion, transformation, analytical models, and historical data.

### Database Schema Design

| Schema | Responsibility |
|---|---|
| `BRONZE` | Ingested Iceberg-based data |
| `RAW` | Raw source datasets loaded into Snowflake |
| `STAGING` | Cleaned and standardized dbt models |
| `MARTS` | Business-oriented fact and dimension models |
| `SNAPSHOTS` | Historical data tracking |

### Important Snowflake Concepts Implemented

**1. Virtual Warehouse**

`ZOMATO_WH` provides the compute resources used for SQL execution and data processing.

**2. Storage Integration**

`ZOMATO_S3_INT` establishes secure connectivity between Snowflake and Amazon S3.

**3. External Stage**

`ZOMATO_RAW_STAGE` provides a reference to the source files stored in S3.

**4. File Format**

`CSV_FMT` defines CSV parsing configurations, including header handling, field enclosure, and NULL values.

**5. COPY INTO**

Snowflake's `COPY INTO` command loads source files from the external stage into raw warehouse tables.

---

## Data Transformation with dbt

The dbt project follows a layered transformation approach.

### STAGING Layer

The staging layer prepares raw source data for downstream analytical modelling.

It standardizes column names, data types, and source values while creating consistent datasets.

**Staging Models**

| Model | Description |
|---|---|
| `stg_food` | Cleaned food records |
| `stg_menu` | Standardized menu records |
| `stg_order_items` | Cleaned order-item records |
| `stg_orders` | Standardized order transactions |
| `stg_restaurants` | Cleaned restaurant information |
| `stg_reviews` | Standardized customer reviews |
| `stg_users` | Cleaned customer records |

### MARTS Layer

The marts layer contains analytical models designed around business entities and transactional events.

**Dimension Models**

| Model | Description |
|---|---|
| `dim_customer` | Customer attributes |
| `dim_date` | Calendar and date attributes |
| `dim_food` | Food item attributes |
| `dim_restaurants` | Restaurant attributes |

**Fact Models**

| Model | Description |
|---|---|
| `fct_orders` | Order-level transactional information |
| `fact_order_items` | Order-item-level transactional information |

**Business Analytical Models**

| Model | Purpose |
|---|---|
| `mart_daily_city_revenune` | City-level revenue analysis |
| `mart_delivery_sla` | Delivery performance analysis |
| `mart_restaurants_performance` | Restaurant performance analysis |
| `mart_review_insights` | Customer review insights |

### dbt Features Implemented

- **Sources:** Define and document source datasets using `source()`.
- **Model References:** Manage model dependencies using `ref()`.
- **Materializations:** Organize models as views and tables.
- **Incremental Models:** Process new or updated records efficiently.
- **Merge Strategy:** Match incoming records using unique keys.
- **Data Quality Tests:** Validate uniqueness, null values, relationships, and accepted values.
- **Snapshots:** Track historical changes using Slowly Changing Dimension Type 2 concepts.

---

## Dimensional Data Modelling

![Zomato Dimensional Data Model](docs/data-modeling/dimensional_model.png)

*Figure 2: Dimensional Data Model*

The project uses dimensional modelling to organize warehouse data for analytical queries.

Fact tables represent measurable business events, while dimension tables provide descriptive context.

### Fact-Centred Models

**FCT_ORDERS**

Stores order-level transactional information and supports analysis of order status, customer activity, and order performance.

**FACT_ORDER_ITEMS**

Stores individual order-item information and supports food-level and item-level analysis.

The project maintains separate fact-centred models because order-level and order-item-level transactions represent different analytical grains.

### Dimension Tables

- `DIM_CUSTOMER`
- `DIM_DATE`
- `DIM_FOOD`
- `DIM_RESTAURANTS`

These dimensions provide descriptive attributes for analysing business transactions.

### Incremental Processing

The `fct_orders` model uses incremental materialization with a MERGE strategy.

Configuration includes:

- Materialization: `incremental`
- Unique key: `order_id`
- Schema change handling: `append_new_columns`

This allows dbt to process new or updated records without rebuilding the complete fact model on every execution.

### Historical Data Tracking

dbt snapshots are implemented to preserve historical versions of selected records using SCD Type 2 concepts.

This supports tracking changes over time rather than retaining only the latest record state.

---

## Workflow Orchestration – Apache Airflow

Apache Airflow manages the execution and dependencies of the batch data pipeline.

The project uses a Docker-based Airflow environment with LocalExecutor and PostgreSQL for metadata management.

**DAG Name:** `zomato_batch`

### Main Pipeline Tasks

| Task | Responsibility |
|---|---|
| `reload_raw` | Reloads raw source data into Snowflake |
| `dbt_build_core` | Executes core dbt models and associated tests |
| `enrich_reviews` | Executes AI-based customer review enrichment |

### DAG Execution Flow

```text
       reload_raw
            |
            v
      dbt_build_core
            |
            v
       enrich_reviews
```

Airflow manages task dependencies, execution status, scheduling, and logs.

Docker Compose manages the Airflow services and their supporting PostgreSQL database.

---

## AI Integration

The project integrates locally hosted language models through Ollama to extend the data warehouse with AI-powered analytical capabilities.

### 1. Customer Review Enrichment

Customer reviews contain unstructured text that is difficult to analyse directly using traditional SQL queries.

The project uses the local `qwen2.5:3b` model to extract structured information from review text.

**Enriched Attributes**

| Attribute | Description |
|---|---|
| `sentiment_label` | Positive, Negative, or Neutral |
| `sentiment_score` | Numerical sentiment score between -1 and 1 |
| `topic` | Classified review category |
| `key_issue` | Short description of the main customer concern |

**Review Categories**

- Food Quality
- Delivery
- Pricing
- Service
- Packaging
- Other

**Output Table:**

`ZOMATO.AI.REVIEW_ENRICHED`

The enriched information makes customer feedback available for structured SQL analysis.

### 2. Natural Language to SQL

The project includes a Streamlit application that converts natural-language questions into SQL queries using the Qwen 2.5 3B model.

The application connects to Snowflake and executes validated queries against supported analytical tables.

**Example Business Questions**

- Which cities generate the highest revenue?
- What is the total number of orders by city?
- What is the order cancellation rate?
- Which restaurants have the highest performance?
- What are the major customer complaints?

**Text-to-SQL Workflow**

```text
      User Question
            |
            v
     Streamlit App
            |
            v
       Ollama LLM
            |
            v
       SQL Generation
            |
            v
      SQL Validation
            |
            v
        Snowflake
            |
            v
     Query Execution
            |
            v
     Analytical Results
```

The application applies SQL validation to restrict generated queries to supported read-only operations.

### 3. Review Embeddings and RAG

The project also includes a review retrieval workflow using embeddings generated through `nomic-embed-text`.

Review embeddings are stored in a Parquet file and used to retrieve semantically relevant reviews.

The retrieval workflow supports finding customer feedback based on meaning and context rather than relying exclusively on keyword matching.

This provides the foundation for retrieval-augmented review analysis.

---

## Repository Structure

```text
zomato-data-engineering-ai-pipeline/
│
├── aws/
│   └── README.md
│
├── snowflake/
│   ├── 01_setup.sql
│   ├── 02_storage_integration.sql
│   ├── 03_stage_and_formats.sql
│   ├── 04_raw_tables.sql
│   └── 05_copy_into.sql
│
├── airflow/
│   ├── dags/
│   │   └── zomato_batch.py
│   └── docker-compose.yaml
│
├── zomato/
│   ├── models/
│   │   ├── staging/
│   │   └── marts/
│   ├── snapshots/
│   ├── tests/
│   ├── dbt_project.yml
│   └── README.md
│
├── ai/
│   ├── enrich_review.py
│   ├── rag_chat.py
│   ├── text_to_sql.py
│   └── example.env
│
├── docs/
│   ├── README.md
│   ├── architecture/
│   │   └── data_pipeline_architecture.png
│   └── data-modeling/
│       └── dimensional_model.png
│
├── .gitignore
└── README.md
```

*The structure represents the logical organization of the project. Individual filenames and locations should match the committed repository.*

---

## Project Setup and Execution

### Prerequisites

- Python 3.x
- Docker and Docker Compose
- Git
- AWS account with S3 permissions
- Snowflake account
- dbt Core with Snowflake adapter
- Ollama

### 1. Clone the Repository

```bash
git clone https://github.com/Vaishu8561/zomato-data-engineering-ai-pipeline.git

cd zomato-data-engineering-ai-pipeline
```

### 2. Configure AWS and Snowflake

Configure the AWS S3 bucket and required IAM permissions.

Execute the Snowflake SQL setup scripts in the following order:

```text
01_setup.sql
02_storage_integration.sql
03_stage_and_formats.sql
04_raw_tables.sql
05_copy_into.sql
```

These scripts configure the warehouse, database, schemas, storage integration, external stage, file format, raw tables, and data loading.

### 3. Configure dbt

Navigate to the dbt project directory:

```bash
cd zomato
```

Configure the Snowflake connection in the local dbt profile.

Validate the connection:

```bash
dbt debug
```

Build the core transformation models:

```bash
dbt build --exclude tag:ai
```

### 4. Start Airflow

Navigate to the Airflow directory:

```bash
cd airflow
```

Configure the required environment variables using the provided example configuration.

Start the services:

```bash
docker compose up -d
```

Access the Airflow web interface:

```text
http://localhost:8080
```

Locate the `zomato_batch` DAG and trigger the configured workflow.

### 5. Configure Ollama

Pull the required local models:

```bash
ollama pull qwen2.5:3b

ollama pull nomic-embed-text
```

Start the Ollama service:

```bash
ollama serve
```

### 6. Run the AI Applications

Start the Text-to-SQL application:

```bash
streamlit run ai/text_to_sql.py
```

Start the review retrieval application:

```bash
streamlit run ai/rag_chat.py
```

Run review enrichment using:

```bash
python ai/enrich_review.py
```

Ensure the required Snowflake and Ollama configurations are available before running the applications.

---

## Key Engineering Concepts Demonstrated

| Concept | Implementation |
|---|---|
| ETL and ELT | Data ingestion and warehouse transformation |
| Data Lake | Raw dataset storage in Amazon S3 |
| Cloud Data Warehouse | Snowflake database and virtual warehouse |
| Storage Integration | Secure S3 connectivity |
| External Stage | Accessing S3 files from Snowflake |
| COPY INTO | Loading CSV files into Snowflake |
| Layered Architecture | BRONZE, RAW, STAGING, and MARTS schemas |
| Dimensional Modelling | Fact and dimension table design |
| Star Schema | Fact-centred analytical models |
| Incremental Processing | dbt incremental MERGE |
| SCD Type 2 | Historical data tracking through snapshots |
| Data Quality | dbt schema and data tests |
| Workflow Orchestration | Airflow DAGs and task dependencies |
| Containerization | Docker and Docker Compose |
| LLM Integration | Local review classification |
| Text Embeddings | Semantic representation of review text |
| RAG | Retrieval-based review analysis |
| Text-to-SQL | Natural-language analytical queries |

---

## Author

**Vaishnavi Duchal**

GitHub: [@Vaishu8561](https://github.com/Vaishu8561)

**Project Repository:** [Zomato Data Engineering & AI Analytics Pipeline](https://github.com/Vaishu8561/zomato-data-engineering-ai-pipeline)
