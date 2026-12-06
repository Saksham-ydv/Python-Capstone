# Bank Account Simulator

## 1. Problem Statement

The project is a menu-driven Python application for basic banking operations. A user can create a savings or current account, deposit money, withdraw money, check the balance and view transaction analysis. Account and transaction details are stored in CSV files.

## 2. Objectives

- Perform basic account operations through a menu.
- Validate user input and prevent invalid withdrawals.
- Apply classes, inheritance, encapsulation and polymorphism.
- Store records in CSV files.
- Analyse transaction data with Pandas and NumPy.
- Display three charts and save a short insights summary.

## 3. Main Modules

- **main.py:** Menu, input validation and account operations.
- **models.py:** Account, SavingsAccount, CurrentAccount and InsufficientBalanceError.
- **storage.py:** Reads and writes account and transaction CSV files.
- **analysis.py:** Cleans data, calculates statistics, writes insights and creates charts.
- **generate_data.py:** Creates 30 sample accounts and 60 sample transactions.

## 4. Unit-wise Concept Mapping

| Unit | Concepts | Where they appear |
|---|---|---|
| Unit 1 | while loop, if-elif, break, continue, type casting, f-strings | main.py menu and input validation |
| Unit 2 | Functions, lists, tuples, sets, dictionaries, recursion, list comprehension, frequency counting, sorting | main.py and analysis.py |
| Unit 3 | Constructors, encapsulation, inheritance, polymorphism, CSV storage, custom exception, lambda sort key | models.py, storage.py and main.py |
| Unit 4 | Pandas cleaning/filtering/grouping, NumPy statistics, three Matplotlib charts, insights text file | analysis.py |

## 5. Object-Oriented Design

The Account class stores the balance in a private attribute. SavingsAccount and CurrentAccount inherit from Account and override account_type(). InsufficientBalanceError is raised when a withdrawal is greater than the available balance.

## 6. Data and Analysis

The data generator creates 30 fictional accounts and 60 transaction records. The analysis removes duplicate and incomplete records, converts numeric columns, filters invalid amounts and groups transactions by month and type.

NumPy is used to calculate the mean, maximum, minimum and standard deviation. Transactions above the mean-plus-standard-deviation threshold are treated as outliers for this demonstration.

The program creates:
1. Account balance over time (line chart).
2. Deposits versus withdrawals per month (bar chart).
3. Transaction amount distribution with an outlier threshold (histogram).

A summary is written to data/insights.txt.

## 7. Demonstration Example

For the first sample account, the opening balance is Rs. 10,000. A deposit of Rs. 500 changes it to Rs. 10,500. A withdrawal of Rs. 3,000 leaves Rs. 7,500.

## 8. Conclusion

The project brings together Python fundamentals, data structures, functions, object-oriented programming, CSV file handling and basic data analysis in one application. It is a learning project and is not intended for real banking use.
