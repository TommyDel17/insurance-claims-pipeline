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

SELECT
    claim_id,
    first_name,
    last_name,
    policy_type,
    days_to_report,
    claim_amount
FROM claims_full
WHERE days_to_report > 30
ORDER BY days_to_report DESC;