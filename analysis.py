import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def recursive_total(values):
    if not values:
        return 0
    return values[0] + recursive_total(values[1:])

def show_summary(transactions):
    if not transactions:
        print("No transactions available for analysis.")
        return
    data = pd.DataFrame(transactions)
    data["amount"] = pd.to_numeric(data["amount"])
    deposits = data[data["type"] == "Deposit"]["amount"].sum()
    withdrawals = data[data["type"] == "Withdrawal"]["amount"].sum()
    amounts = data["amount"].tolist()
    print("\n===== TRANSACTION SUMMARY =====")
    print(f"Total transactions: {len(data)}")
    print(f"Total deposits: ₹{deposits:.2f}")
    print(f"Total withdrawals: ₹{withdrawals:.2f}")
    print(f"Average transaction: ₹{np.mean(amounts):.2f}")
    print(f"Largest transaction: ₹{np.max(amounts):.2f}")
    print(f"Recursive total of transactions: ₹{recursive_total(amounts):.2f}")

def create_charts(transactions):
    if not transactions:
        return
    data = pd.DataFrame(transactions)
    data["amount"] = pd.to_numeric(data["amount"])
    totals = data.groupby("type")["amount"].sum()
    totals.plot(kind="bar", title="Deposits and Withdrawals")
    plt.ylabel("Amount (₹)")
    plt.tight_layout()
    plt.show()

    totals.plot(kind="pie", autopct="%1.1f%%", title="Transaction Amount Share")
    plt.ylabel("")
    plt.tight_layout()
    plt.show()

    data["amount"].plot(kind="hist", bins=8, title="Transaction Amount Distribution")
    plt.xlabel("Amount (₹)")
    plt.tight_layout()
    plt.show()
