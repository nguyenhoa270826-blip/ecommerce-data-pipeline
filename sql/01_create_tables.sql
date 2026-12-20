CREATE TABLE dim_date(
    date_key INT PRIMARY KEY,
    full_date DATE NOT NULL UNIQUE,
    year INT NOT NULL,
    month INT NOT NULL,
    month_name VARCHAR(20) NOT NULL,
    quarter INT NOT NULL,
    day INT NOT NULL,
    day_of_week INT NOT NULL,
    day_name VARCHAR(20) NOT NULL,
    is_weekend BOOLEAN NOT NULL
);

CREATE TABLE dim_product(
    product_key SERIAL PRIMARY KEY,
    stock_code VARCHAR(20) NOT NULL UNIQUE,
    description TEXT NOT NULL,
);

CREATE TABLE dim_customer(
    customer_key SERIAL PRIMARY KEY,
    customer_id VARCHAR(20) NOT NULL UNIQUE,
    country VARCHAR(20) NOT NULL
);

CREATE TABLE fact_order(
    order_line_key BIGSERIAL PRIMARY KEY,
    invoice_no VARCHAR(20) NOT NULL,
    product_key INT NOT NULL REFERENCES dim_product(product_key),
    customer_key INT NOT NULL REFERENCES dim_customer(customer_key),    
    date_key INT NOT NULL REFERENCES dim_date(date_key),
    invoice_date TIMESTAMP NOT NULL,
    quantity INT NOT NULL CHECK (quantity > 0),
    unit_price NUMERIC(12,3) NOT NULL CHECK (unit_price > 0),
    revenue NUMERIC(14,2) NOT NULL CHECK (revenue>=0)
);

CREATE INDEX idx_fact_orders_date_key ON fact_orders(date_key);
CREATE INDEX idx_fact_orders_prodcut_key ON fact_orders(product_key);
CREATE INDEX idx_fact_orders_customer_key ON fact_orders(customer_key);
CREATE INDEX idx_fact_orders_invoice_no ON fact_orders(invoice_no);