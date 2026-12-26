\# Insurance Claims Pipeline



A data pipeline that moves legacy-style insurance data into a modern Python and PostgreSQL setup.



\## Why I built this



I work with IBM i (AS400) systems in the insurance domain, using DB2, RPGLE and CLLE.

I built this project to learn modern data engineering tools and show how my

experience with legacy insurance data carries over to them.



\## What it does so far



\- Designed a PostgreSQL database with three linked tables: customers, policies and claims

\- Wrote a Python script that generates realistic sample data as CSV files

\- Every policy links to a real customer, and every claim links to a real policy



\## Project structure



\- `data/` – sample CSV files (customers, policies, claims)

\- `sql/` – SQL scripts that create the database tables

\- `src/` – Python source code

\- `tests/` – automated tests (coming soon)



\## Tools used



\- Python

\- PostgreSQL

\- SQL

\- Git and GitHub



\## How to run it



1\. Create a PostgreSQL database called `insurance\_db`

2\. Run `sql/01\_create\_tables.sql` to create the tables

3\. Run `py src/generate\_sample\_data.py` to create the CSV files in `data/`



\## What's next



\- Load the CSV data into PostgreSQL using Python

\- Add data quality checks and automated tests

\- Build a simple dashboard to show claims trends

