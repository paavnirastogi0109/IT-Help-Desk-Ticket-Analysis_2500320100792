-- Oracle SQL star schema
CREATE TABLE dim_priority (
 priority_key NUMBER(1) PRIMARY KEY,
 priority_name VARCHAR2(20) UNIQUE NOT NULL,
 sla_target_hours NUMBER(3) NOT NULL CHECK (sla_target_hours > 0)
);
CREATE TABLE dim_category (
 category_key NUMBER(2) PRIMARY KEY,
 category_name VARCHAR2(40) UNIQUE NOT NULL
);
CREATE TABLE dim_status (
 status_key NUMBER(1) PRIMARY KEY,
 status_name VARCHAR2(20) UNIQUE NOT NULL
);
CREATE TABLE dim_date (
 date_key NUMBER(8) PRIMARY KEY,
 full_date DATE UNIQUE NOT NULL,
 calendar_year NUMBER(4) NOT NULL,
 month_number NUMBER(2) NOT NULL CHECK (month_number BETWEEN 1 AND 12)
);
CREATE TABLE fact_ticket (
 ticket_id VARCHAR2(20) PRIMARY KEY,
 created_at TIMESTAMP NOT NULL, closed_at TIMESTAMP NULL,
 priority_key NUMBER(1) NOT NULL REFERENCES dim_priority(priority_key),
 category_key NUMBER(2) NOT NULL REFERENCES dim_category(category_key),
 status_key NUMBER(1) NOT NULL REFERENCES dim_status(status_key),
 assignee_group VARCHAR2(40) NOT NULL,
 reopened NUMBER(1) DEFAULT 0 NOT NULL CHECK (reopened IN (0,1)),
 resolution_hours NUMBER(10,2), sla_target_hours NUMBER(3),
 sla_breached NUMBER(1) CHECK (sla_breached IN (0,1)),
 CONSTRAINT ck_resolution_nonnegative CHECK (resolution_hours IS NULL OR resolution_hours >= 0)
);
