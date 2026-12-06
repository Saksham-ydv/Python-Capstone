# Bank Management System - Project Report

## Introduction

The Bank Management System is a menu-based Python program. It helps a user perform basic banking operations and keeps account and transaction records in CSV files.

## Objectives

- Create and manage savings and current accounts.
- Deposit and withdraw money.
- Check balances and view account details.
- Store transaction records for later use.
- Summarise transaction data and display charts.

## Modules

**main.py:** Displays the menu and handles user choices.

**models.py:** Defines the account classes. SavingsAccount and CurrentAccount inherit common operations from Account.

**storage.py:** Creates the data files and reads or saves account and transaction records.

**analysis.py:** Uses Pandas and NumPy to calculate transaction statistics and Matplotlib to display charts.

**generate_data.py:** Adds a small sample dataset for testing.

## How it works

When the program starts, it loads account details from the CSV file. The user selects an operation from the menu. After a deposit or withdrawal, the updated balance is saved and a transaction row is added to the transaction file. The analysis option reads these records and calculates totals and averages.

## Concepts used

- Functions and modules
- Conditional statements and loops
- Classes, objects and inheritance
- Exception handling
- CSV file handling
- Pandas and NumPy
- Matplotlib charts
- Recursion for adding transaction amounts

## Conclusion

This project brings together basic Python programming, object-oriented programming, file handling and data analysis in one application. It can be extended with features such as login, account statements and interest calculation.
