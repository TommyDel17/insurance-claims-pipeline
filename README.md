# Insurance Claims Pipeline

A data pipeline that moves legacy-style insurance data into a modern Python and PostgreSQL setup.

## Why I built this

I work with IBM i (AS400) systems in the insurance domain, using DB2, RPGLE and CLLE.
I built this project to learn modern data engineering tools and show how my
experience with legacy insurance data carries over to them.

## What it does so far

- Designed a PostgreSQL database with three linked tables: customers, policies and claims
- Generates realistic sample data as CSV files, where every policy links to a real customer and every claim links to a real policy
- Loads all three CSV files into PostgreSQL with one script (`load_all.py`)
- Can be run again safely: it clears and reloads the tables inside one transaction, so a failed run leaves the existing data untouched
- Checks the row count of each table after loading, and rolls back the whole load if any count doesn't match

## Project structure

- `data/` – sample CSV files (customers, policies, claims)
- `sql/` – SQL script that creates the database tables
- `src/generate_sample_data.py` – creates the sample CSV files
- `src/load_all.py` – loads the CSV files into PostgreSQL and checks the row counts
- `src/test_connection.py` – checks that Python can connect to the database
- `tests/` – automated tests (coming soon)
- `.env.example` – template for the database connection settings
- `requirements.txt` – list of Python libraries the project needs

## Tools used

- Python
- PostgreSQL
- SQL
- psycopg (connects Python to PostgreSQL)
- python-dotenv (reads the connection settings from `.env`)
- Git and GitHub

## How to run it

These steps are for Windows, using Git Bash, with Python and PostgreSQL already installed.

1. Copy the project to your PC:
   `git clone https://github.com/TommyDel17/insurance-claims-pipeline.git`
2. Go into the project folder:
   `cd insurance-claims-pipeline`
3. Create a virtual environment:
   `py -m venv .venv`
4. Activate it (you should see `(.venv)` in the terminal):
   `source .venv/Scripts/activate`
5. Install the required libraries:
   `python -m pip install -r requirements.txt`
6. Create your own settings file from the template:
   `cp .env.example .env`
   Then open `.env` and replace the password placeholder with your own PostgreSQL password.
7. In PostgreSQL (for example, using pgAdmin), create a database called `insurance_db`, then run `sql/01_create_tables.sql` in it to create the tables.
8. Check the connection:
   `python src/test_connection.py`
9. Create the sample data:
   `python src/generate_sample_data.py`
10. Load the data into PostgreSQL:
    `python src/load_all.py`

## What's next

- Add data quality checks, for example to catch policies marked as active after their expiry date
- Add automated tests with pytest
- Use SQL to build business metrics such as claims per month and loss ratio
- Build a simple dashboard to show claims trends
