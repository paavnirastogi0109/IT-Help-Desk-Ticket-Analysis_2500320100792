# Manual Verification — 20 Tickets

The analysis script writes the first 20 closed-ticket checks to `reports/manual_verification.csv`. Independently verify each row using:

`resolution_hours = (closed_at - created_at).total_seconds() / 3600`

Compare with exported `resolution_hours` using a tolerance of 0.01 hours. Verify the SLA flag against the assumed priority target: Critical 4, High 8, Medium 24, Low 72 hours. The targets are project assumptions, not a contractual SLA.
