INSERT INTO dim_priority VALUES (1,'Critical',4);
INSERT INTO dim_priority VALUES (2,'High',8);
INSERT INTO dim_priority VALUES (3,'Medium',24);
INSERT INTO dim_priority VALUES (4,'Low',72);
INSERT INTO dim_category VALUES (1,'Network');
INSERT INTO dim_category VALUES (2,'Hardware');
INSERT INTO dim_category VALUES (3,'Software');
INSERT INTO dim_category VALUES (4,'Access');
INSERT INTO dim_category VALUES (5,'Email');
INSERT INTO dim_status VALUES (1,'Open');
INSERT INTO dim_status VALUES (2,'In Progress');
INSERT INTO dim_status VALUES (3,'Resolved');
INSERT INTO dim_status VALUES (4,'Closed');
COMMIT;
-- Import cleaned CSVs with Oracle SQL Developer Import Data.
-- Map priority/category/status text values to dimension keys before loading fact_ticket.
