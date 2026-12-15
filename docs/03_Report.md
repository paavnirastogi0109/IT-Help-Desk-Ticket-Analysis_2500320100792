# Final Project Report — IT Help-Desk Ticket Analysis

## Abstract
This project demonstrates a reproducible workflow for analysing synthetic IT help-desk ticket data using Python, Oracle SQL, Excel and Power BI preparation.

## Problem
Help-desk teams need to understand ticket workload, resolution time and service-level performance.

## Data and cleaning
The generator creates 500 records with a fixed seed and deliberate data-quality issues. Cleaning removes duplicate ticket IDs while logging the count, standardises text, parses timestamps, flags invalid labels and retains unresolved records.

## Design
A star schema uses FactTicket with DimPriority, DimCategory, DimStatus and DimDate. Oracle DDL is in `sql/schema.sql`.

## Implementation
Python scripts generate, clean and analyse data. SQL scripts provide seven business queries and a performance view. Dashboard instructions, DAX measures and an Excel workflow are included.

## Results
The current reproducible run produced 499 unique tickets, 356 tickets with valid resolution durations, average resolution of 19.97 hours, SLA breach percentage of 44.23%, 59 reopened tickets, 141 unresolved or missing-close tickets and 156 weekend-created tickets. These are synthetic-data results only.

## Insights and recommendations
Use priority/category exports to identify high-volume areas. Review categories with longer average resolution times and priorities with high breach rates. Investigate reopened tickets and distinguish unresolved tickets from invalid timestamps before operational decisions.

## Testing
The pipeline tests cover unique ticket IDs, required fields, valid value ranges, SLA flags and closed-duration consistency. Twenty sample durations are independently recomputed.

## Limitations
The dataset is synthetic. SLA targets are assumed. Resolution time uses elapsed calendar hours rather than business hours. Power BI Desktop is required to create the `.pbix` file.

## Conclusion
The project provides a repeatable foundation for help-desk KPI analysis and cross-tool validation.

## References
Project-generated synthetic data and documentation. No external operational dataset is used.
