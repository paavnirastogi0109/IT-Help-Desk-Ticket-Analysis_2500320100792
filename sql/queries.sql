-- Q1 Total tickets
SELECT COUNT(*) total_tickets FROM fact_ticket;
-- Q2 Tickets by priority
SELECT p.priority_name,COUNT(*) ticket_count FROM fact_ticket f
JOIN dim_priority p ON p.priority_key=f.priority_key GROUP BY p.priority_name;
-- Q3 Tickets by category
SELECT c.category_name,COUNT(*) ticket_count FROM fact_ticket f
JOIN dim_category c ON c.category_key=f.category_key GROUP BY c.category_name;
-- Q4 Average resolution time
SELECT ROUND(AVG(resolution_hours),2) avg_resolution_hours FROM fact_ticket
WHERE resolution_hours IS NOT NULL;
-- Q5 SLA breach percentage among closed tickets with a result
SELECT ROUND(100*SUM(CASE WHEN sla_breached=1 THEN 1 ELSE 0 END)/
NULLIF(COUNT(sla_breached),0),2) sla_breach_pct FROM fact_ticket WHERE sla_breached IS NOT NULL;
-- Q6 Reopened tickets
SELECT COUNT(*) reopened_tickets FROM fact_ticket WHERE reopened=1;
-- Q7 Weekend-created tickets
SELECT COUNT(*) weekend_tickets FROM fact_ticket
WHERE TO_CHAR(created_at,'DY','NLS_DATE_LANGUAGE=ENGLISH') IN ('SAT','SUN');
CREATE OR REPLACE VIEW vw_helpdesk_performance AS
SELECT p.priority_name,c.category_name,COUNT(*) ticket_count,
ROUND(AVG(f.resolution_hours),2) avg_resolution_hours,
SUM(CASE WHEN f.sla_breached=1 THEN 1 ELSE 0 END) sla_breaches
FROM fact_ticket f JOIN dim_priority p ON p.priority_key=f.priority_key
JOIN dim_category c ON c.category_key=f.category_key
GROUP BY p.priority_name,c.category_name;
