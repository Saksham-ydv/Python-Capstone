# Bank Management System

## Introduction

The Bank Management System is a menu-driven Python application for basic banking operations. It supports account creation, deposits, withdrawals, balance enquiry, account listing and transaction analysis.

## Objectives

- Create savings and current accounts.
- Deposit and withdraw money with basic validation.
- Display account balances and saved accounts.
- Store account and transaction data in CSV files.
- Calculate transaction totals and descriptive statistics.
- Generate bar, pie and histogram charts.

## Main Modules

- **main.py:** Displays the menu and handles account operations.
- **models.py:** Defines Account, SavingsAccount, CurrentAccount and InsufficientBalanceError.
- **storage.py:** Reads and writes account and transaction CSV files.
- **analysis.py:** Uses Pandas and NumPy for calculations and Matplotlib for charts.
- **generate_data.py:** Creates the sample demonstration records.

## Python Concepts Used

Classes and objects, encapsulation, inheritance, polymorphism, exception handling, recursion, CSV file handling and modular programming.

## Demonstration

The sample run starts with an opening balance of Rs. 10,000. A deposit of Rs. 500 and a withdrawal of Rs. 3,000 result in a final balance of Rs. 7,500.

The two transaction amounts are Rs. 500 and Rs. 3,000. Their average is Rs. 1,750, maximum is Rs. 3,000, minimum is Rs. 500 and population standard deviation is Rs. 1,250. Total deposits are Rs. 500, total withdrawals are Rs. 3,000 and the net transaction amount is -Rs. 2,500.

## Conclusion

The project demonstrates a modular Python application using object-oriented programming, file handling, exception handling and basic data analysis. It is an educational project and not a production banking system.
