# Power BI Desktop Guide

1. Open Power BI Desktop → Get data → Text/CSV.
2. Import `data/clean/tickets_clean.csv`.
3. In Model view, connect dimension keys to matching fact keys (one-to-many, single-direction).
4. Create a Date table, then Mark as date table.
5. Add slicers for Created Date, Priority, Category, Status and Assignee Group.
6. Add KPI cards for Total Tickets, Closed Tickets, Average Resolution Hours and SLA Breach %.
7. Add bar charts for tickets by priority/category, a line chart for monthly ticket volume and a stacked column for status by priority.
8. Enable drill-down on date and drill-through to ticket details using ticket_id.

## DAX measures
```DAX
Total Tickets = DISTINCTCOUNT(FactTicket[ticket_id])
Closed Tickets =
CALCULATE([Total Tickets], FactTicket[status] IN {"Closed", "Resolved"})
Average Resolution Hours =
AVERAGEX(FILTER(FactTicket, NOT ISBLANK(FactTicket[resolution_hours])), FactTicket[resolution_hours])
SLA Breaches = CALCULATE([Total Tickets], FactTicket[sla_breached] = 1)
Closed Tickets With SLA Result =
CALCULATE([Total Tickets], NOT ISBLANK(FactTicket[sla_breached]))
SLA Breach % = DIVIDE([SLA Breaches], [Closed Tickets With SLA Result], 0)
Reopened Tickets = CALCULATE([Total Tickets], FactTicket[reopened] = TRUE())
Open Tickets = CALCULATE([Total Tickets], FactTicket[status] IN {"Open", "In Progress"})
```

SLA breach denominator includes only closed tickets with a valid SLA result. A `.pbix` must be created and saved in Power BI Desktop; this repository provides the source data and build guide.
