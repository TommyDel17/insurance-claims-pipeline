DROP VIEW IF EXISTS claims_full;

CREATE OR REPLACE VIEW claims_full AS
SELECT
    cl.claim_id,
    cl.policy_id,
    cl.date_of_loss,
    cl.date_reported,
    cl.date_reported - cl.date_of_loss AS days_to_report,
    cl.claim_cause,
    cl.claim_status,
    cl.claim_amount,
    cl.amount_paid,
    cl.closed_date,
    p.customer_id,
    p.policy_type,
    p.policy_status,
    p.annual_premium,
    c.first_name,
    c.last_name,
    c.county
FROM claims cl
JOIN policies p ON cl.policy_id = p.policy_id
JOIN customers c ON p.customer_id = c.customer_id;

DROP VIEW IF EXISTS claims_by_cause;

CREATE VIEW claims_by_cause AS
SELECT
    claim_cause,
    COUNT(*) AS number_of_claims,
    SUM(claim_amount) AS total_claimed,
    ROUND(AVG(claim_amount), 2) AS average_claim
FROM claims_full
GROUP BY claim_cause;


DROP VIEW IF EXISTS claims_by_month;

CREATE VIEW claims_by_month AS
SELECT
    TO_CHAR(date_of_loss, 'YYYY-MM') AS loss_month,
    COUNT(*) AS number_of_claims,
    SUM(claim_amount) AS total_claimed
FROM claims_full
GROUP BY loss_month;