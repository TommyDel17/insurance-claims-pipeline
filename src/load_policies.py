import csv 
import os 
import psycopg
from dotenv import load_dotenv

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
def empty_to_none(value):
    if value == "":
        return None
    else:
        return value

# Read the settings from the .env file
load_dotenv()

with open("data/policies.csv",newline="",encoding="utf-8") as csv_file:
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
        cursor.executemany(INSERT_POLICY_SQL, cleaned_rows)

print('Inserted', len(cleaned_rows),'policies')

