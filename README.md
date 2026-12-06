# Bank Management System

A menu-driven Python project for creating bank accounts, making deposits and withdrawals, checking balances and analysing transaction records.

## Features

- Savings and current accounts
- Deposit, withdrawal and balance enquiry
- Input validation and insufficient-balance handling
- CSV storage for accounts and transactions
- Transaction statistics using Pandas and NumPy
- Account balance over time, monthly deposit/withdrawal comparison and transaction outlier charts
- A transaction insights text file

## Run the project

Install the required libraries:

```bash
pip install -r requirements.txt
```

Create the sample dataset (30 accounts and 60 transactions):

```bash
python generate_data.py
```

Start the program:

```bash
python main.py
```

Choose option 6 to view the analysis and charts. The analysis also creates `data/insights.txt`.

## Project files

- `main.py` - menu and banking operations
- `models.py` - account classes and custom exception
- `storage.py` - CSV file handling
- `analysis.py` - data cleaning, statistics, insights and charts
- `generate_data.py` - sample data generator
- `docs/flowchart_and_dry_run.md` - program flow and a sample dry run
- `project_report.md` - project report and unit-wise concept mapping

The sample records are fictional and are only for demonstrating the program.
