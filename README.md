# Retail Data Warehouse Project

## 1. Project Overview

This project implements an end-to-end Retail Data Warehouse pipeline using Python, Pandas, and PostgreSQL.

The pipeline extracts customer, product, and order data from CSV files, performs data cleaning and transformation, and loads the processed data into PostgreSQL dimension and fact tables.

It also includes staging tables, duplicate prevention, transaction handling, logging, and data reconciliation.

## 2. Technologies Used

- Python
- Pandas
- PostgreSQL
- Psycopg
- SQL
- Git and GitHub
- Visual Studio Code

## 3. Project Architecture

The project follows an ETL architecture:

1. **Extract:** Read customer, product, and order data from CSV files.
2. **Transform:** Clean and validate customer and product records using Pandas.
3. **Load:** Load customer and product data into dimension tables.
4. **Staging:** Load order records into a PostgreSQL staging table.
5. **Fact Loading:** Load order records into the fact table by joining staging data with dimension tables.
6. **Validation:** Verify record counts and check for unmatched records.
7. **Logging:** Record pipeline execution details and errors in timestamped log files.

## 4. Database Design

The project uses a PostgreSQL database named `retail_dw`.

### Dimension Tables

- `dim_customer` – Stores customer information.
- `dim_product` – Stores product information.

### Fact Table

- `fact_orders` – Stores order transaction details, quantities, prices, and line amounts.

### Staging Table

- `staging_orders` – Temporarily stores extracted order records before fact table loading.

## 5. Project Structure

```text
retail-data-warehouse/
│
├── data/
│   ├── customers.csv
│   ├── products.csv
│   ├── orders.csv
│   └── archive/
│
├── src/
│   ├── extract.py
│   ├── transform.py
│   ├── load_dimensions.py
│   ├── fact_table.py
│   └── main.py
│
├── sql/
│   ├── 01_create_tables.sql
│   ├── 02_insert_dimensions.sql
│   ├── 03_insert_fact_orders.sql
│   └── 04_sales_queries.sql
│
├── requirements.txt
├── README.md
└── .gitignore
```

## 6. Pipeline Execution

Run the pipeline from the project root directory:

```bash
python src/main.py
```

The pipeline extracts, transforms, and loads the retail data into PostgreSQL.

## 7. Data Quality and Reliability

The project implements:

- Missing-value handling.
- Duplicate prevention.
- Database primary and foreign key constraints.
- Staging and fact table reconciliation.
- Transaction commit and rollback handling.
- Exception handling and logging.
- Timestamp-based execution log files.

## 8. Logging

Each pipeline execution generates a separate timestamped log file in:

```text
data/archive/
```

These logs help track pipeline execution, database operations, and errors.

## 9. Project Objective

The objective is to demonstrate practical Data Engineering skills, including Python-based ETL development, relational database design, SQL operations, data validation, transaction management, and pipeline monitoring.

## 10. Future Enhancements

- Incremental data loading.
- Automated pipeline scheduling.
- Cloud-based data storage.
- Advanced data quality checks.
- Pipeline monitoring and alerting.