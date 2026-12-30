
# Zomato Data Engineering and AI Analytics Pipeline

## Technical Project Report

---

## 1. Abstract

The Zomato Data Engineering and AI Analytics Pipeline is an end-to-end data engineering project designed to transform raw food delivery datasets into structured, analytics-ready information.

The project integrates Amazon S3, Snowflake, dbt, Apache Airflow, Docker, Python, Ollama, and Streamlit to establish a batch-oriented data processing and analytics workflow.

Raw CSV datasets are stored in Amazon S3 and loaded into Snowflake using a secure storage integration. dbt is used to clean, standardize, transform, and organize the data into staging and mart layers. Apache Airflow coordinates the pipeline tasks, while Docker provides a consistent execution environment.

The project also incorporates AI-based customer review enrichment and natural-language analytics. A locally hosted Large Language Model (LLM) is used to analyse customer reviews, while a Streamlit-based Text-to-SQL application allows users to ask analytical questions in natural language and retrieve results from Snowflake.

The overall objective is to demonstrate the practical application of modern data engineering concepts, cloud data warehousing, workflow orchestration, dimensional modelling, and AI-assisted analytics.

---

## 2. Introduction

Food delivery platforms generate large volumes of data through customer registrations, restaurant information, food menus, orders, order items, and customer reviews.

This data can provide valuable business insights, but raw datasets are not immediately suitable for analytical reporting. They may contain inconsistent formats, unstandardized values, duplicate records, missing information, and relationships that require transformation.

The Zomato Data Engineering and AI Analytics Pipeline addresses these requirements by implementing a structured data processing architecture.

The system follows a layered approach in which raw data is first stored, then transformed into standardized datasets, and finally organized into business-oriented analytical models.

The project also explores how AI can improve the accessibility and interpretation of customer feedback and analytical data.

### 2.1 Project Scope

The project covers the following areas:

- Cloud-based raw data storage using Amazon S3.
- Data ingestion into Snowflake.
- Data transformation using dbt.
- Dimensional data modelling.
- Incremental data processing.
- Historical data management through snapshots.
- Workflow orchestration using Apache Airflow.
- Containerized execution using Docker.
- AI-based customer review analysis.
- Natural-language-to-SQL analytics using Streamlit and Ollama.

---

## 3. Problem Statement

Raw food delivery datasets contain information from multiple business entities, including customers, restaurants, food items, orders, and reviews.

Analysing these datasets directly can be difficult because the information is distributed across multiple files and requires cleaning, standardization, and integration.

Traditional manual processing also makes it difficult to maintain repeatable workflows, manage dependencies, and efficiently prepare analytical datasets.

Additionally, extracting insights from customer reviews and allowing non-technical users to query analytical data require additional processing capabilities.

Therefore, a structured data engineering solution is required to:

1. Centralize raw datasets.
2. Load data into a scalable analytical warehouse.
3. Transform raw records into structured models.
4. Organize data for business reporting.
5. Automate pipeline execution.
6. Extract useful information from customer reviews.
7. Simplify analytical queries through natural-language interaction.

---

## 4. Project Objectives

The major objectives of this project are:

1. To implement a cloud-based data ingestion workflow using Amazon S3 and Snowflake.
2. To establish a layered data architecture for organizing raw, transformed, and analytical data.
3. To use dbt for modular and maintainable SQL transformations.
4. To design fact and dimension models for analytical queries.
5. To implement incremental processing for supported fact models.
6. To maintain historical changes using dbt snapshots.
7. To automate pipeline execution using Apache Airflow.
8. To use Docker for environment consistency.
9. To apply AI techniques to classify and enrich customer reviews.
10. To develop a natural-language interface for querying analytical data.

---

## 5. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and AI integration |
| SQL | Data loading, transformation, and analytical queries |
| Amazon S3 | Cloud-based raw data storage |
| AWS IAM | Access and permission management |
| Snowflake | Cloud data warehouse |
| dbt | Data transformation and modelling |
| Apache Airflow | Workflow orchestration |
| Docker | Containerization and environment management |
| Ollama | Local LLM execution |
| Qwen 2.5 3B | Review analysis and Text-to-SQL generation |
| Nomic Embed Text | Text embedding generation for semantic retrieval |
| Streamlit | Interactive analytics application |
| Pandas | Data handling and processing |
| Git and GitHub | Version control and project documentation |

---

## 6. System Architecture

The project follows an end-to-end batch data processing architecture.

### 6.1 Data Architecture Diagram

**Insert your Data Architecture diagram here.**

Suggested image location:

`docs/architecture/data_pipeline_architecture.png`

### 6.2 Architecture Components

The architecture consists of the following major components.

**1. Source Data**

The project uses seven categories of Zomato datasets:

- Country
- Users
- Restaurants
- Orders
- Order Items
- Menu
- Reviews

These datasets are provided in CSV format.

**2. Amazon S3 – Raw Storage**

Amazon S3 acts as the cloud-based storage layer.

The source CSV files are uploaded to the project's S3 bucket under the `raw/` directory.

This provides centralized storage before data ingestion into Snowflake.

**3. Snowflake – Data Warehouse**

Snowflake serves as the central cloud data warehouse.

The source data is loaded into Snowflake using an external stage and storage integration.

The RAW schema stores ingested source data.

**4. dbt – Data Transformation**

dbt manages SQL-based transformations.

It processes raw datasets into staging models and then creates business-oriented analytical models in the MARTS schema.

**5. Apache Airflow – Orchestration**

Airflow coordinates pipeline execution by defining task dependencies and managing workflow execution.

**6. AI and Serving Layer**

The AI components process customer reviews and support natural-language analytics.

Streamlit provides an interactive interface for users to access analytical functionality.

Snowflake Snowsight can also be used to explore and query warehouse data.

### 6.3 Overall Data Flow

The overall data flow is:

`Source CSV Files → Amazon S3 → Snowflake RAW → dbt STAGING → dbt MARTS → Analytics and AI Applications`

Airflow coordinates the relevant processing tasks.

---

## 7. Data Sources and Dataset Description

The project uses seven source dataset categories.

| Dataset | Description |
|---|---|
| Country | Country-related information |
| Users | Customer details |
| Restaurants | Restaurant information |
| Orders | Order-level transaction information |
| Order Items | Individual items associated with orders |
| Menu | Food and menu information |
| Reviews | Customer feedback and ratings |

### 7.1 Dataset Volume

The following record counts were observed in the project datasets:

| Dataset | Records |
|---|---:|
| Food | 371,561 |
| Menu | 1,179,936 |
| Order Items | 22,998,179 |
| Orders | 10,000,000 |
| Restaurants | 148,541 |
| Reviews | 300,000 |
| Users | 100,000 |

These counts describe the source dataset volumes and should not be interpreted as the final row counts of every transformed model.

---

## 8. End-to-End Data Pipeline Workflow

The pipeline is organized into multiple processing stages.

### 8.1 Source Data Preparation

The source datasets are maintained in CSV format.

Each dataset represents a different business entity or transaction category.

### 8.2 Data Upload to Amazon S3

The CSV files are uploaded to the project's S3 bucket.

The raw directory acts as the landing location for the source files.

### 8.3 Loading Data into Snowflake

Snowflake accesses the S3 data through a configured storage integration.

An external stage provides a reference to the source location.

The configured CSV file format specifies properties such as:

- File type: CSV
- Header handling
- Field enclosure
- NULL value handling
- Column-count mismatch handling

The source records are then loaded into Snowflake RAW tables.

### 8.4 Transformation with dbt

dbt processes the raw data through two major transformation layers:

- STAGING
- MARTS

The staging layer standardizes the source data.

The marts layer creates analytical models for business reporting.

### 8.5 Workflow Orchestration

Apache Airflow coordinates the execution of the implemented pipeline tasks.

### 8.6 AI-Based Processing

The review enrichment component analyses customer review text and produces structured information for downstream use.

### 8.7 Data Consumption

The processed information can be explored through Snowflake and the Streamlit-based analytics application.

---

## 9. Data Warehouse Architecture – Snowflake

Snowflake is used as the central data warehouse for storing and analysing structured project data.

### 9.1 Database Configuration

The main database is:

`ZOMATO`

The configured virtual warehouse is:

`ZOMATO_WH`

The project also uses the `DBT_ROLE` role for the relevant dbt and pipeline operations.

### 9.2 Schema Organization

The project organizes warehouse objects into separate schemas.

| Schema | Responsibility |
|---|---|
| BRONZE | Bronze-layer data associated with the ingestion architecture |
| RAW | Raw source data loaded into Snowflake |
| STAGING | Cleaned and standardized dbt models |
| MARTS | Business-ready analytical models |
| SNAPSHOTS | Historical record tracking using dbt snapshots |

The BRONZE and RAW layers have distinct roles in the project's architecture. They should not be treated as interchangeable schemas.

### 9.3 Storage Integration

The storage integration named `ZOMATO_S3_INT` establishes the configured connection between Snowflake and Amazon S3.

It allows Snowflake to access the authorized S3 location without embedding AWS access credentials directly into SQL loading commands.

### 9.4 External Stage

The project uses the external stage:

`@ZOMATO.RAW.ZOMATO_RAW_STAGE`

The stage provides a Snowflake reference to the configured S3 data location.

### 9.5 Role of the Virtual Warehouse

A Snowflake virtual warehouse provides compute resources for executing SQL operations.

It is used to execute queries, load data, and perform transformations.

The warehouse is separate from the database storage layer.

---

## 10. Data Modelling and Schema Design

Data modelling is an important part of the project because raw business datasets must be organized into structures that support efficient analytical queries.

The project uses dimensional modelling principles to organize business entities and transactional information.

### 10.1 Data Modelling Diagram

**Insert your Data Modelling diagram here.**

Suggested image location:

`docs/data-modeling/dimensional_model.png`

### 10.2 Fact Tables

Fact tables store measurable business events or transactions.

The project includes two important fact-centred models:

**FCT_ORDERS**

This model represents order-level information.

It supports analysis such as:

- Total orders
- Order status
- Revenue analysis
- Customer order activity
- Delivery performance
- Cancellation analysis

The order identifier is used as the incremental model's unique key.

**FACT_ORDER_ITEMS**

This model represents individual items associated with orders.

It supports more detailed analysis at the order-item level.

The two fact models represent different levels of business detail and should not be treated as a single fact table.

### 10.3 Dimension Tables

Dimension tables provide descriptive information used to analyse business transactions.

The project includes the following dimension models:

| Dimension | Purpose |
|---|---|
| DIM_CUSTOMER | Customer-related attributes |
| DIM_DATE | Calendar and date-related attributes |
| DIM_FOOD | Food-related attributes |
| DIM_RESTAURANTS | Restaurant-related attributes |

These dimensions provide descriptive context for analytical queries.

### 10.4 Analytical Mart Models

The project also creates business-oriented mart models.

Examples include:

- `MART_DAILY_CITY_REVENUNE`
- `MART_DELIVERY_SLA`
- `MART_RESTAURANTS_PERFORMANCE`
- `MART_REVIEW_INSIGHTS`

These models organize information for reporting and analytical use cases.

### 10.5 Star Schema

A star schema is a dimensional modelling approach in which a central fact table connects to related dimension tables.

The fact table stores measurable events, while dimension tables provide descriptive context.

The project uses fact-centred dimensional models to support order and order-item analysis.

The exact relationships and join keys should be interpreted from the project's data modelling diagram and implemented dbt model definitions.

---

## 11. Data Transformation and Modelling with dbt

dbt is used to transform data inside Snowflake through SQL-based models.

It provides a modular approach to building, testing, and maintaining data transformations.

### 11.1 Staging Models

The staging layer prepares raw source data for downstream use.

The project includes staging models such as:

- `stg_food`
- `stg_menu`
- `stg_order_items`
- `stg_orders`
- `stg_restaurants`
- `stg_reviews`
- `stg_users`

Typical staging operations include:

- Renaming columns.
- Converting data types.
- Standardizing values.
- Handling inconsistent source formats.
- Preparing data for downstream transformations.

### 11.2 Mart Models

The marts layer contains business-oriented models.

It includes dimension tables, fact tables, and aggregated analytical models.

These models are designed to support reporting and analytical queries.

### 11.3 dbt Sources

The `source()` function references source tables defined in dbt source configuration files.

It establishes the relationship between dbt models and their upstream data sources.

### 11.4 dbt References

The `ref()` function references another dbt model.

It allows dbt to identify model dependencies and construct the appropriate execution order.

### 11.5 Incremental Models

Incremental models process new or changed records instead of rebuilding the entire target table during every run.

The project uses incremental processing for `FCT_ORDERS`.

Its configuration uses:

- Materialization: Incremental
- Strategy: Merge
- Unique key: `order_id`
- Schema change handling: `append_new_columns`

This approach helps reduce unnecessary reprocessing when supported incremental conditions are met.

### 11.6 dbt Snapshots

dbt snapshots are used to maintain historical versions of records when the configured snapshot strategy detects changes.

The project maintains a separate `SNAPSHOTS` schema for this purpose.

Snapshots support historical analysis instead of retaining only the latest version of a record.

### 11.7 Data Quality Tests

dbt tests help validate model data.

The project uses tests such as:

- `unique`
- `not_null`
- `relationships`
- `accepted_values`

For example, the order fact model includes checks for order identifier uniqueness and non-null values, customer relationships, and accepted order statuses.

These tests help identify data quality issues before analytical results are consumed.

---

## 12. Workflow Orchestration Using Apache Airflow

Apache Airflow is used to coordinate the execution of pipeline tasks.

A Directed Acyclic Graph (DAG) defines the workflow structure and task dependencies.

### 12.1 DAG Implementation

The project uses a DAG named:

`zomato_batch`

The latest documented implementation includes the following main processing tasks:

1. `reload_raw`
2. `dbt_build_core`
3. `enrich_reviews`

### 12.2 Task Responsibilities

**reload_raw**

Responsible for reloading the raw source data into the Snowflake RAW layer.

**dbt_build_core**

Executes the core dbt transformation workflow to build the required staging and analytical models.

**enrich_reviews**

Executes the review enrichment component to process customer review data using the AI workflow.

### 12.3 DAG and Task Dependencies

Airflow allows tasks to be connected through dependencies.

This ensures that a downstream task executes according to the configured workflow order.

### 12.4 Benefits of Airflow

- Centralized workflow management.
- Task dependency management.
- Execution monitoring.
- Failure visibility.
- Repeatable pipeline execution.
- Easier maintenance of multi-step workflows.

The actual schedule and task dependencies are defined by the DAG configuration.

---

## 13. AI Integration and Analytics

The project extends traditional data engineering functionality by integrating AI-based processing and natural-language analytics.

Two main capabilities are explored:

1. Customer review enrichment.
2. Natural-language analytics using Text-to-SQL.

### 13.1 Customer Review Enrichment

Customer reviews contain unstructured textual information.

Analysing every review manually is difficult, especially when the dataset contains a large number of records.

The project uses a locally hosted LLM through Ollama to classify and enrich review text.

The primary classification model is:

`qwen2.5:3b`

### 13.2 Review Enrichment Attributes

The enrichment workflow produces structured attributes such as:

| Attribute | Description |
|---|---|
| SENTIMENT_LABEL | Positive, negative, or neutral classification |
| SENTIMENT_SCORE | Numerical sentiment score |
| TOPIC | Main category associated with the review |
| KEY_ISSUE | Short description of the identified issue |

The configured topic categories include:

- Food Quality
- Delivery
- Pricing
- Service
- Packaging
- Other

The enriched review information is written to:

`ZOMATO.AI.REVIEW_ENRICHED`

This structured information can support customer feedback analysis and review-based insights.

### 13.3 Text-to-SQL Application

The project includes a Streamlit-based Text-to-SQL application.

It allows users to enter analytical questions in natural language.

For example:

- Which cities have the highest revenue?
- Which cuisine receives the most orders?
- What is the average delivery time by city?
- What is the cancellation rate by payment method?

The LLM generates a SQL query based on the available schema information.

The application validates the generated query before execution and uses Snowflake to retrieve the results.

The application is designed to restrict execution to approved read-only analytical queries.

### 13.4 Role of Streamlit

Streamlit provides the user interface for:

- Entering natural-language questions.
- Displaying generated SQL.
- Viewing query results.
- Exploring tabular output.
- Displaying supported visualizations.
- Downloading query results where implemented.

---

## 14. Key Learning Concepts

This project provides practical exposure to important data engineering and AI concepts.

### 14.1 ETL vs ELT

**ETL** stands for Extract, Transform, Load.

Data is transformed before being loaded into the target system.

**ELT** stands for Extract, Load, Transform.

Data is first loaded into the target platform and then transformed using its processing capabilities.

**Project Application:**

The project follows an ELT-oriented approach. Raw datasets are loaded into Snowflake first, and dbt performs transformations inside the warehouse.

### 14.2 Data Lake vs Data Warehouse

A data lake stores data in its original or minimally processed form and can support different data formats.

A data warehouse stores structured and organized data optimized for analytical queries.

**Project Application:**

Amazon S3 is used for raw file storage, while Snowflake acts as the central analytical warehouse.

### 14.3 Medallion Architecture

Medallion Architecture organizes data into progressive layers.

- Bronze: Raw ingested data.
- Silver: Cleaned and standardized data.
- Gold: Business-ready analytical data.

**Project Application:**

The project follows this layered approach through its Snowflake RAW, dbt STAGING, and dbt MARTS layers.

### 14.4 Fact and Dimension Tables

Fact tables store measurable business events, while dimension tables store descriptive information.

**Project Application:**

The project uses order and order-item fact-centred models with customer, date, food, and restaurant dimensions.

### 14.5 Primary Key and Foreign Key

A primary key uniquely identifies a record in a table.

A foreign key represents a relationship to a key in another table.

**Project Application:**

Identifiers such as `ORDER_ID`, `CUSTOMER_ID`, and `RESTAURANT_ID` help identify records and establish relationships between business entities.

The exact key constraints and relationships depend on the implemented model definitions.

### 14.6 Incremental Loading

Incremental loading processes only the records that meet the configured new-or-changed record conditions.

It avoids rebuilding the entire target dataset unnecessarily.

**Project Application:**

The `FCT_ORDERS` model uses incremental merge processing with `order_id` as its unique key.

### 14.7 Slowly Changing Dimension Type 2

SCD Type 2 is a technique for preserving historical changes in dimension records.

Instead of overwriting an existing record, a new version can be created when tracked attributes change.

**Project Application:**

The project uses dbt snapshots to maintain historical record versions.

### 14.8 Data Quality Testing

Data quality testing checks whether datasets satisfy expected rules.

Common checks include uniqueness, non-null values, accepted values, and relationships.

**Project Application:**

dbt tests are used to validate important model properties, including order identifiers and customer relationships.

### 14.9 Workflow Orchestration

Workflow orchestration manages the execution order and dependencies of multiple processing tasks.

**Project Application:**

Apache Airflow coordinates raw data loading, core dbt transformations, and review enrichment through the `zomato_batch` DAG.

### 14.10 Snowflake Storage Integration

A storage integration establishes a secure configuration for accessing supported external cloud storage locations.

**Project Application:**

The `ZOMATO_S3_INT` integration connects Snowflake with the authorized Amazon S3 location.

### 14.11 Docker and Containerization

Docker packages applications and their dependencies into containers.

Containers help maintain consistent execution environments across development and deployment systems.

**Project Application:**

Docker Compose is used to run the local Airflow environment and its supporting services.

### 14.12 Embeddings

Embeddings represent text as numerical vectors.

These vectors capture semantic information and can be compared to identify text with similar meanings.

**Project Application:**

The project uses the `nomic-embed-text` model for generating embeddings as part of its local semantic retrieval workflow.

### 14.13 Retrieval-Augmented Generation (RAG)

RAG combines information retrieval with language generation.

Relevant information is retrieved first and then provided to the language model as context for generating an answer.

**Project Application:**

The project explores retrieval-based customer review analysis, where relevant review information can be retrieved to support responses to user questions.

### 14.14 Text-to-SQL

Text-to-SQL converts natural-language questions into SQL queries.

A language model interprets the question and generates a query based on the supplied database schema.

**Project Application:**

The Streamlit application uses Ollama to generate SQL and Snowflake to execute validated analytical queries.

---

## 15. Project Setup and Execution

This section describes the major components required to configure and run the project.

### 15.1 Prerequisites

The following tools and services are required:

- Python
- Docker and Docker Compose
- AWS account with an S3 bucket
- Snowflake account
- dbt with the Snowflake adapter
- Apache Airflow
- Ollama
- Streamlit
- Git

### 15.2 AWS Configuration

1. Create or configure the S3 bucket.
2. Upload the source CSV datasets to the `raw/` directory.
3. Configure the required IAM permissions.
4. Configure Snowflake access to the authorized S3 location.

### 15.3 Snowflake Configuration

1. Create the required database and warehouse.
2. Configure the project schemas.
3. Configure the storage integration.
4. Create the external stage.
5. Configure the CSV file format.
6. Load the source datasets into the RAW schema.

### 15.4 dbt Configuration

1. Install dbt and the Snowflake adapter.
2. Configure the dbt project.
3. Configure the Snowflake profile.
4. Validate the connection using `dbt debug`.
5. Execute the required dbt models and tests.

### 15.5 Airflow Configuration

1. Configure the Airflow environment.
2. Start the required Docker Compose services.
3. Place the DAG in the configured DAG directory.
4. Verify that the DAG is available.
5. Execute and monitor the pipeline tasks.

### 15.6 AI Application Configuration

1. Install and start Ollama.
2. Pull the required local language and embedding models.
3. Configure the required environment variables.
4. Configure Snowflake connectivity.
5. Start the Streamlit application.
6. Test review enrichment and analytical questions.

### 15.7 Configuration and Security

Credentials and environment-specific settings should be stored in environment variables or protected configuration files.

Sensitive files such as `.env`, private keys, and passwords must not be committed to GitHub.

Example environment files should contain placeholder values only.

---

## 16. Conclusion

The Zomato Data Engineering and AI Analytics Pipeline demonstrates the integration of modern data engineering technologies into a structured analytical workflow.

Amazon S3 provides raw data storage, Snowflake acts as the central warehouse, and dbt manages data transformation and dimensional modelling.

Apache Airflow coordinates the processing workflow, while Docker supports a consistent local execution environment.

The AI components extend the pipeline by enabling customer review enrichment, semantic retrieval, and natural-language interaction with analytical data.

Through this project, practical experience is gained in cloud storage, data ingestion, warehouse architecture, dimensional modelling, incremental processing, historical data management, workflow orchestration, data quality testing, and AI-assisted analytics.

Overall, the project demonstrates how raw datasets can be transformed into structured, reusable, and business-oriented analytical information through a combination of data engineering and AI technologies.
