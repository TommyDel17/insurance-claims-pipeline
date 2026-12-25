CREATE TABLE customers (
    customer_id    INTEGER       PRIMARY KEY,
    first_name     VARCHAR(50)   NOT NULL,
    last_name      VARCHAR(50)   NOT NULL,
    date_of_birth  DATE,
    occupation     VARCHAR(100),
    address_line1  VARCHAR(100),
    address_line2  VARCHAR(100),
    town           VARCHAR(50),
    county         VARCHAR(50),
    eircode        VARCHAR(8),
    email          VARCHAR(100),
    phone          VARCHAR(20),
    created_date   DATE          NOT NULL
);

CREATE TABLE policies (
    policy_id            INTEGER        PRIMARY KEY,
    customer_id          INTEGER        NOT NULL REFERENCES customers(customer_id),
    policy_type          VARCHAR(20)    NOT NULL,
    inception_date       DATE           NOT NULL,
    expiry_date          DATE           NOT NULL,
    annual_premium       NUMERIC(10,2)  NOT NULL,
    policy_status        VARCHAR(20)    NOT NULL,
    cancellation_date    DATE,
    cancellation_reason  VARCHAR(100)
);

CREATE TABLE claims (
    claim_id             INTEGER        PRIMARY KEY,
    policy_id            INTEGER        NOT NULL REFERENCES policies(policy_id),
    date_of_loss         DATE           NOT NULL,
    date_reported        DATE           NOT NULL,
    claim_cause          VARCHAR(100)   NOT NULL,
    claim_status         VARCHAR(20)    NOT NULL,
    claim_amount         NUMERIC(10,2)  NOT NULL,
    amount_paid          NUMERIC(10,2),
    closed_date          DATE
);