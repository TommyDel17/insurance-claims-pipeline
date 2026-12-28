import csv 
import os 
import psycopg
from dotenv import load_dotenv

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
def empty_to_none(value):
    if value == "":
        return None
    else:
        return value

# Read the settings from the .env file
load_dotenv()

with open("data/customers.csv",newline="",encoding="utf-8") as csv_file:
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
        cursor.executemany(INSERT_CUSTOMER_SQL, cleaned_rows)

print('Inserted', len(cleaned_rows),'customers')

