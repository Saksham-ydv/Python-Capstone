# Bank Management System

This is a Python project for managing basic bank accounts and transactions. It uses classes, CSV files and simple data analysis.

## Features

- Create savings and current accounts
- Deposit and withdraw money
- Check account balance
- View all accounts
- Save account details and transactions in CSV files
- View transaction totals and basic statistics
- Display bar, pie and histogram charts

## Requirements

Python 3. Install the required libraries with:

```bash
pip install -r requirements.txt
```

## Run the project

Open a terminal in the project folder and run:

```bash
python main.py
```

The program creates the `data` folder and CSV files automatically if they do not exist.

To restore the included sample accounts and transactions, run:

```bash
python generate_data.py
```

Note: running the sample-data script replaces the current CSV data.

## Project files

- `main.py` - menu and main program
- `models.py` - account classes and balance operations
- `storage.py` - reading and writing CSV files
- `analysis.py` - transaction summary and charts
- `generate_data.py` - creates sample data
- `data/` - account and transaction records
- `project_report.md` - short project report

## Concepts used

Python functions, loops, conditional statements, exception handling, classes, inheritance, CSV file handling, Pandas, NumPy and Matplotlib.
