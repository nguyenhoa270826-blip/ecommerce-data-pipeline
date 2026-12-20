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
- [X] Step 2: Clean data (types, dates, duplicates, cancelled orders)
- [X] Step 3: Design star schema: fact_orders, dim_product, dim_customer, dim_date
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

## Data warehouse design (star schema)

Grain of `fact_orders`: one row = one product line in one invoice.

- `fact_orders` (524,878 rows, 18,499 invoices): invoice_no, product_key, customer_key, date_key, invoice_date, quantity, unit_price, revenue
- `dim_product` (3,922 products): product_key, stock_code, description
- `dim_customer` (4,338 customers + 1 Unknown member): customer_key, customer_id, country
- `dim_date` (374 calendar days, 305 with orders): date_key, full_date, year, month, month_name, quarter, day, day_of_week, day_name, is_weekend

Rows with missing CustomerID (132,186) point to the Unknown customer
(customer_key = -1) so revenue is never lost in joins.
Special stock codes (POST, DOT, M, AMAZONFEE, ...) are kept so total
revenue reconciles; they are excluded from product rankings.
Table definitions: `sql/01_create_tables.sql`.