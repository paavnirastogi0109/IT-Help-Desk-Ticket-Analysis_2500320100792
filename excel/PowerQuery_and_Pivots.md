# Excel Route — Power Query and Pivot Dashboard

1. Excel → Data → Get Data → From Text/CSV → select data/raw/tickets_raw.csv.
2. Choose Transform Data. Set created_at and closed_at to Date/Time; set ticket_id to Text.
3. Trim and Clean text columns; standardise priority/category/status using Replace Values.
4. Retain a duplicate-count query before removing duplicates on ticket_id. Do not remove rows with missing closed_at: these are unresolved tickets.
5. Replace conversion errors with null only after recording their count; Close & Load to a table.
6. Build PivotTables: ticket count by priority; ticket count by category; status by priority; average resolution by category; SLA breach count by priority.
7. Add slicers for priority, category, status and assignee_group; add a date timeline for created_at.

## Cross-check formulas
- Total rows: =COUNTA(Tickets[ticket_id])
- Unique tickets: =ROWS(UNIQUE(Tickets[ticket_id]))
- Closed durations: =COUNT(Tickets[resolution_hours])
- Average resolution: =AVERAGE(Tickets[resolution_hours])
- Breach count: =COUNTIF(Tickets[sla_breached],1)
- Breach %: =IFERROR(COUNTIF(Tickets[sla_breached],1)/COUNT(Tickets[sla_breached]),0)
