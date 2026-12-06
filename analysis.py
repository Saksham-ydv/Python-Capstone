import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def recursive_sum(values):
    if len(values) == 0:
        return 0
    return values[0] + recursive_sum(values[1:])


def show_summary(transactions):
    if not transactions:
        print("No transactions available.")
        return

    data = pd.DataFrame(transactions)
    data = data.drop_duplicates()
    data = data.dropna()

    if data.empty:
        print("No valid transaction records found.")
        return

    data["amount"] = pd.to_numeric(data["amount"], errors="coerce")
    data = data.dropna(subset=["amount"])

    if data.empty:
        print("No valid transaction amounts found.")
        return

    grouped = data.groupby("type")["amount"].sum()
    amounts = data["amount"].to_numpy()

    deposits = grouped.get("Deposit", 0)
    withdrawals = grouped.get("Withdrawal", 0)
    average = np.mean(amounts)
    maximum = np.max(amounts)
    minimum = np.min(amounts)
    standard_deviation = np.std(amounts)
    net_amount = deposits - withdrawals

    print("\nTransaction Summary:")
    print(grouped)
    print(f"Average: {average:.1f}")
    print(f"Maximum: {maximum:.1f}")
    print(f"Minimum: {minimum:.1f}")
    print(f"Standard Deviation: {standard_deviation:.1f}")
    print(f"Total Deposits: {deposits:.1f}")
    print(f"Total Withdrawals: {withdrawals:.1f}")
    print(f"Total Transactions: {len(data)}")
    print(f"Net Transaction Amount: {net_amount:.1f}")
    print(f"Recursive Sum: {recursive_sum(amounts.tolist()):.1f}")


def create_charts(transactions):
    if not transactions:
        return

    data = pd.DataFrame(transactions).drop_duplicates().dropna()
    if data.empty:
        return

    data["amount"] = pd.to_numeric(data["amount"], errors="coerce")
    data = data.dropna(subset=["amount"])
    if data.empty:
        return

    totals = data.groupby("type")["amount"].sum()

    totals.plot(kind="bar", title="Transaction Summary")
    plt.xlabel("Type")
    plt.ylabel("Amount")
    plt.tight_layout()
    plt.show()

    totals.plot(kind="pie", autopct="%1.1f%%", title="Transaction Distribution")
    plt.ylabel("")
    plt.tight_layout()
    plt.show()

    data["amount"].plot(kind="hist", bins=8, title="Transaction Amount Distribution")
    plt.xlabel("Amount")
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.show()
