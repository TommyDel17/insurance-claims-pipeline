import os

import psycopg
from dotenv import load_dotenv



# Read the settings from the .env file
load_dotenv()

COLUMNS_SQL = """
    SELECT column_name, data_type
    FROM information_schema.columns
    WHERE table_name = %s
    ORDER BY ordinal_position;
"""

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

        for table in ["customers", "policies", "claims"]:
            print()
            print(f"Columns of the table {table}")
            print("*" * 50)

            cursor.execute(COLUMNS_SQL, (table,))
            columns = cursor.fetchall()

            for column in columns:
                print(column[0], "-", column[1])