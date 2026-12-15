# Software Requirements Specification

## 1. Introduction
The system analyses IT help-desk ticket records to describe workload and service performance.

## 2. Overall description
**Users:** student analyst, help-desk supervisor and project evaluator.
**Constraints:** results depend on the supplied dataset; synthetic records do not represent a real service desk; SLA targets are project assumptions.

## 3. Functional requirements
| ID | Requirement | Priority |
|---|---|---|
| FR1 | Load raw ticket records from CSV | High |
| FR2 | Validate required fields and ticket identifiers | High |
| FR3 | Clean dates, categories, status and priority values without silently dropping records | High |
| FR4 | Calculate resolution hours for closed tickets | High |
| FR5 | Calculate priority-based SLA target and breach flag | High |
| FR6 | Summarise tickets by priority, category, status and month | High |
| FR7 | Export cleaned data, quality log, KPI tables and charts | Medium |
| FR8 | Provide SQL queries and dashboard-ready measures | Medium |

## 4. Non-functional requirements
| ID | Requirement | Measurement |
|---|---|---|
| NFR1 | Reproducibility | Same fixed seed produces same raw data |
| NFR2 | Data traceability | Every cleaning rule appears in data_quality_log.csv |
| NFR3 | Accuracy | Python and SQL ticket counts/KPIs reconcile |
| NFR4 | Usability | README run steps and labelled charts are provided |
| NFR5 | Maintainability | Generation, cleaning, analysis and SQL are separate files |

## 5. Data requirements
Ticket ID, created timestamp, closed timestamp, priority, category, status, assignee group, reopened flag and SLA target. Closed timestamp may be blank for open tickets. Raw data intentionally includes duplicates, missing values, inconsistent labels and invalid timestamps.

## 6. Acceptance criteria
- Average resolution hours and SLA-breach percentage are calculated with denominators clearly stated.
- Ticket counts by priority and category are available.
- Resolution time is independently verified for 20 tickets.
- Reopened tickets, tickets without close times and weekend tickets are reported.
- Python checks pass and SQL is provided for independent reconciliation.
