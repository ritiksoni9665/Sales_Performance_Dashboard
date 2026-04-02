-- ============================================================
-- Sales Performance Dashboard
-- Author: Ritik Soni
-- Database: MySQL
-- ============================================================

CREATE DATABASE IF NOT EXISTS sales_db;
USE sales_db;

DROP TABLE IF EXISTS sales;

CREATE TABLE sales (
    order_id       VARCHAR(15)    PRIMARY KEY,
    date           DATE           NOT NULL,
    month          TINYINT        NOT NULL,
    quarter        VARCHAR(2)     NOT NULL,
    year           YEAR           NOT NULL,
    region         VARCHAR(20)    NOT NULL,
    category       VARCHAR(30)    NOT NULL,
    product        VARCHAR(50)    NOT NULL,
    quantity       INT            NOT NULL,
    unit_price     DECIMAL(10,2)  NOT NULL,
    discount_pct   TINYINT        DEFAULT 0,
    revenue        DECIMAL(12,2)  NOT NULL,
    cost           DECIMAL(12,2)  NOT NULL,
    profit         DECIMAL(12,2)  NOT NULL,
    profit_margin  DECIMAL(5,2)   NOT NULL
);

-- Load data (update path as needed)
-- LOAD DATA INFILE '/path/to/sales_data.csv'
-- INTO TABLE sales
-- FIELDS TERMINATED BY ','
-- IGNORE 1 ROWS;
