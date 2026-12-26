import os

import psycopg
from dotenv import load_dotenv

# Read the settings from the .env file
load_dotenv()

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
                print(f'Column names of the table {table}')
                print('*' * 50)
                cursor.execute(f"SELECT column_name, data_type FROM information_schema.columns WHERE table_name = '{table}' ORDER BY ordinal_position;")
                row_count = cursor.fetchall()
                for row in row_count:
                    print(row[0],'-',row[1])