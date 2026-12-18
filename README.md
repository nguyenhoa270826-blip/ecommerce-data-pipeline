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
- [ ] Step 1: Explore raw order data with Pandas (shape, columns, missing values, duplicates)
- [ ] Step 2: Clean data (types, dates, duplicates, cancelled orders)
- [ ] Step 3: Design star schema: fact_orders, dim_product, dim_customer, dim_date
- [ ] Step 4: Load cleaned data into PostgreSQL
- [ ] Step 5: SQL metrics: daily revenue, top products, repeat customers (window functions)
- [ ] Step 6: Power BI dashboard + English README with pipeline diagram
- [ ] Step 7 (upgrade): schedule with Airflow, containerize with Docker
