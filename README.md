# E-commerce Sales Data Pipeline

Self-study Data Engineering project: build an ETL pipeline for e-commerce order data,
model a star-schema data warehouse in PostgreSQL, and produce daily revenue,
top-product, and repeat-customer metrics with SQL.

## Architecture

Raw order data (CSV) -> Python/Pandas cleaning -> PostgreSQL star schema -> SQL metrics -> Power BI dashboard

## Project structure

- `data/` raw and processed data (not committed if large)
- `src/` Python ETL scripts
- `sql/` table definitions and metric queries

## Roadmap

- [x] Step 1: Explore raw order data with Pandas (shape, columns, missing values, duplicates)
- [ ] Step 2: Clean data (types, dates, duplicates, cancelled orders)
- [ ] Step 3: Design star schema: fact_orders, dim_product, dim_customer, dim_date
- [ ] Step 4: Load cleaned data into PostgreSQL
- [ ] Step 5: SQL metrics: daily revenue, top products, repeat customers (window functions)
- [ ] Step 6: Power BI dashboard + English README with pipeline diagram
- [ ] Step 7 (upgrade): schedule with Airflow, containerize with Docker



\## Data exploration notes



\- Rows / columns: 541,909 rows, 8 columns (InvoiceNo, StockCode, Description, Quantity, InvoiceDate, UnitPrice, CustomerID, Country)

\- Missing values: Description 1,454; CustomerID 135,080; other columns 0

\- Duplicate rows: 5,268

\- Order date range: 2010-12-01 08:26:00 to 2011-12-09 12:50:00

\- Cancelled orders / negative quantity / negative price: 9,288 / 10,624 / 2 rows

## Data cleaning notes

- Starting rows: 541,909
- Removed exact duplicate rows: 5,268
- Removed cancelled orders (InvoiceNo starting with C): 9,251
- Removed rows with Quantity <= 0: 1,336
- Removed rows with UnitPrice <= 0: 1,176
- Kept rows with missing CustomerID for revenue analysis (132,186 rows); filled missing Description with "Unknown"
- Added Revenue column (Quantity x UnitPrice)
- Final rows / columns: 524,878 / 9
- Total revenue: 10,642,110.80
- Output: data/processed/online_retail_clean.csv (not committed)