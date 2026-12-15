# Loading cleaned CSV data into Oracle

Use Oracle SQL Developer Import Data on each CSV. Load dimension tables first, then map descriptive values in tickets_clean.csv to numeric dimension keys before importing fact_ticket. Preserve blank closed_at, resolution_hours and sla_breached as NULL. Run queries.sql and compare ticket count, average resolution and breach percentage with reports/kpi_summary.csv.
