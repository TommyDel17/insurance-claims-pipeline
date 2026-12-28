import csv
import os

import psycopg
from dotenv import load_dotenv

# Copy these three from your existing load scripts
INSERT_CUSTOMER_SQL = """
    INSERT INTO customers (
        customer_id, first_name, last_name, date_of_birth,
        occupation, address_line1, address_line2, town,
        county, eircode, email, phone, created_date
    )
    VALUES (
        %(customer_id)s, %(first_name)s, %(last_name)s, %(date_of_birth)s,
        %(occupation)s, %(address_line1)s, %(address_line2)s, %(town)s,
        %(county)s, %(eircode)s, %(email)s, %(phone)s, %(created_date)s
    );
"""
INSERT_POLICY_SQL = """
    INSERT INTO policies (
            policy_id, customer_id, policy_type, inception_date,
            expiry_date, annual_premium, policy_status, cancellation_date,
            cancellation_reason
        )
        VALUES (
            %(policy_id)s, %(customer_id)s, %(policy_type)s, %(inception_date)s,
            %(expiry_date)s, %(annual_premium)s, %(policy_status)s, %(cancellation_date)s,
            %(cancellation_reason)s
        );
"""
INSERT_CLAIM_SQL = """
    INSERT INTO claims (
        claim_id, policy_id, date_of_loss, date_reported,
        claim_cause, claim_status, claim_amount, amount_paid,
        closed_date
    )
    VALUES (
        %(claim_id)s, %(policy_id)s, %(date_of_loss)s, %(date_reported)s,
        %(claim_cause)s, %(claim_status)s, %(claim_amount)s, %(amount_paid)s,
        %(closed_date)s
    );
"""


def empty_to_none(value):
    if value == "":
        return None
    else:
        return value


def read_csv(file_path):
    with open(file_path, newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        rows = list(reader)

    cleaned_rows = []

    for row in rows:
        cleaned_row = {}

        for column_name, value in row.items():
            cleaned_row[column_name] = empty_to_none(value)

        cleaned_rows.append(cleaned_row)

    return cleaned_rows


def get_connection():
    # TODO: call load_dotenv(), then
    #       return psycopg.connect(...) with the same five settings as before
    # Read the settings from the .env file
    load_dotenv()

    return psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
    )
        
def load_table(cursor, insert_sql, file_path, table_name):
    rows = read_csv(file_path)
    cursor.executemany(insert_sql, rows)
    print("Inserted", len(rows), "rows into", table_name)


if __name__ == "__main__":
    with get_connection() as connection:
        with connection.cursor() as cursor:
            load_table(cursor, INSERT_CUSTOMER_SQL, "data/customers.csv", "customers")
            load_table(cursor, INSERT_POLICY_SQL, "data/policies.csv", "policies")
            load_table(cursor, INSERT_CLAIM_SQL, "data/claims.csv", "claims")