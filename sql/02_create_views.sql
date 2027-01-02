-- Drop views in reverse order: views built on claims_full first
DROP VIEW IF EXISTS loss_ratio_by_policy_type;
DROP VIEW IF EXISTS claims_by_month;
DROP VIEW IF EXISTS claims_by_cause;
DROP VIEW IF EXISTS claims_full;


-- One row per claim, with its policy and customer details
CREATE VIEW claims_full AS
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


-- Claims totals per claim cause
CREATE VIEW claims_by_cause AS
SELECT
    claim_cause,
    COUNT(*) AS number_of_claims,
    SUM(claim_amount) AS total_claimed,
    ROUND(AVG(claim_amount), 2) AS average_claim
FROM claims_full
GROUP BY claim_cause;


-- Claims totals per month of loss
CREATE VIEW claims_by_month AS
SELECT
    TO_CHAR(date_of_loss, 'YYYY-MM') AS loss_month,
    COUNT(*) AS number_of_claims,
    SUM(claim_amount) AS total_claimed
FROM claims_full
GROUP BY loss_month;


-- Loss ratio per policy type: claims paid / premiums
CREATE VIEW loss_ratio_by_policy_type AS
WITH premiums AS (
    SELECT
        policy_type,
        SUM(annual_premium) AS total_premium
    FROM policies
    GROUP BY policy_type
),
claims_paid AS (
    SELECT
        policy_type,
        SUM(amount_paid) AS total_paid
    FROM claims_full
    GROUP BY policy_type
)
SELECT
    pr.policy_type,
    pr.total_premium,
    cp.total_paid,
    ROUND(cp.total_paid / pr.total_premium * 100, 1) AS loss_ratio_percent
FROM premiums pr
JOIN claims_paid cp ON pr.policy_type = cp.policy_type;