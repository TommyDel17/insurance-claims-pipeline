import csv 
import os 
import psycopg
from dotenv import load_dotenv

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

# Read the settings from the .env file
load_dotenv()

with open("data/claims.csv",newline="",encoding="utf-8") as csv_file:
    reader = csv.DictReader(csv_file)
    rows = list(reader)


cleaned_rows = []

for row in rows:
    cleaned_row = {}

    for column_name, value in row.items():
        cleaned_row[column_name] = empty_to_none(value)

    cleaned_rows.append(cleaned_row)

with psycopg.connect(
    host=os.getenv("DB_HOST"),
    port=os.getenv("DB_PORT"),
    dbname=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
) as connection:
    with connection.cursor() as cursor:
        cursor.execute("SELECT version();")
        version = cursor.fetchone()[0]
        print("Connected to:", version)
        cursor.executemany(INSERT_CLAIM_SQL, cleaned_rows)

print('Inserted', len(cleaned_rows),'claims')

