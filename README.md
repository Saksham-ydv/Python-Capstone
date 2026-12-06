# Bank Management System

A menu-driven Python project for basic banking operations and transaction analysis.

## Features

- Create savings and current accounts
- Deposit and withdraw money
- Check account balance
- Display all accounts
- Store account and transaction details in CSV files
- Calculate transaction totals and statistics
- Generate bar, pie and histogram charts

## Requirements

Python 3 is required. Install the libraries with:

```bash
pip install -r requirements.txt
```

## Run

Start the program from the project folder:

```bash
python main.py
```

To load the sample demonstration data shown in the project report, run:

```bash
python generate_data.py
```

This replaces the current sample CSV records with the demonstration account and transactions.

## Files

- `main.py` - main menu and banking operations
- `models.py` - account classes and custom exception
- `storage.py` - CSV file handling
- `analysis.py` - transaction statistics and charts
- `generate_data.py` - sample data
- `data/` - account and transaction CSV files

## Python concepts

Classes, objects, encapsulation, inheritance, polymorphism, exception handling, recursion, CSV file handling, Pandas, NumPy and Matplotlib.
