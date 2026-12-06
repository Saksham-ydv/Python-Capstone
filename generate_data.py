import csv
import os

os.makedirs("data", exist_ok=True)

accounts = [
    ["1001", "Aarav Sharma", "Savings", "8500.00"],
    ["1002", "Riya Verma", "Current", "12500.00"],
    ["1003", "Kabir Singh", "Savings", "6200.00"]
]

transactions = [
    ["2026-11-01 10:15:00", "1001", "Deposit", "5000.00"],
    ["2026-11-02 12:30:00", "1002", "Deposit", "8000.00"],
    ["2026-11-03 09:20:00", "1001", "Withdrawal", "1500.00"],
    ["2026-11-04 16:45:00", "1003", "Deposit", "3000.00"],
    ["2026-11-05 11:10:00", "1002", "Withdrawal", "2500.00"],
    ["2026-11-06 14:00:00", "1003", "Withdrawal", "800.00"],
    ["2026-11-07 10:35:00", "1001", "Deposit", "2000.00"],
    ["2026-11-08 13:50:00", "1002", "Deposit", "1500.00"]
]

with open("data/accounts.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["account_no", "name", "account_type", "balance"])
    writer.writerows(accounts)

with open("data/transactions.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["date", "account_no", "type", "amount"])
    writer.writerows(transactions)

print("Sample data has been created in the data folder.")
