# Data Dictionary

| Table | Column | Type | Description | Example / rule |
|---|---|---|---|---|
| FactTicket | ticket_id | string | Unique ticket key | TKT00001 |
| FactTicket | created_at | datetime | Ticket creation timestamp | ISO timestamp |
| FactTicket | closed_at | datetime nullable | Closure timestamp | Blank when not closed |
| FactTicket | priority | category | Urgency level | Critical, High, Medium, Low |
| FactTicket | category | category | Issue type | Network, Hardware, Software, Access, Email |
| FactTicket | status | category | Current state | Open, In Progress, Resolved, Closed |
| FactTicket | assignee_group | category | Support team | Service Desk, Network Team, Applications |
| FactTicket | reopened | boolean | Whether ticket was reopened | 0 or 1 |
| FactTicket | resolution_hours | decimal nullable | Hours between creation and closure | Non-negative |
| FactTicket | sla_target_hours | integer | Assumed target by priority | Critical 4, High 8, Medium 24, Low 72 |
| FactTicket | sla_breached | boolean nullable | Resolution exceeds target | 1 or 0 for closed tickets |
| DimDate | date_key | integer | Date key | YYYYMMDD |
| DimPriority | priority_key | integer | Priority surrogate key | 1–4 |
| DimCategory | category_key | integer | Category surrogate key | 1–5 |
| DimStatus | status_key | integer | Status surrogate key | 1–4 |
