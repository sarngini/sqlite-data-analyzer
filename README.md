# SQLite Data Analyzer

A Python and SQLite pipeline that takes data from a CSV file and allows SQL analytics to be run on it to find spending patterns. 

## Description of Files

* `setup_db.py` -- Initializes local SQLite database (`expenses.db`) and defines `transactions` table
* `transactions.csv` -- A sample raw dataset (can be replaced), containung itemized expenses, categories. and dollar amounts for expenses
* `ingest_data.py` -- Parses `transactions.csv` using the built-in `csv.DictReader` and uses parametrized SQL Queries (prevents duplicate rows and SQL injection) to insert records
* `analyze.py` -- Executes the actual analytical SQL queries, creates the summary reports in terminal

## How to Run

Initialize SQLite database: `python setup_db.py`
Ingest CSV Data: `python ingest_data.py`
Run SQL Analytics: `python analyze.py`
