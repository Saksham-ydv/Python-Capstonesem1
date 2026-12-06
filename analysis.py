import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

INSIGHTS_FILE = os.path.join("data", "insights.txt")


def recursive_sum(values):
    if len(values) == 0:
        return 0
    return values[0] + recursive_sum(values[1:])


def amount_generator(values):
    for value in values:
        yield value


def prepare_data(transactions):
    data = pd.DataFrame(transactions)
    if data.empty:
        return data

    data = data.drop_duplicates()
    data = data.dropna(subset=["date", "account_no", "type", "amount", "balance"])
    data["amount"] = pd.to_numeric(data["amount"], errors="coerce")
    data["balance"] = pd.to_numeric(data["balance"], errors="coerce")
    data = data.dropna(subset=["amount", "balance"])
    data = data[data["amount"] > 0]
    data["date"] = pd.to_datetime(data["date"], errors="coerce")
    data = data.dropna(subset=["date"])
    data["month"] = data["date"].dt.to_period("M").astype(str)
    return data


def show_summary(transactions):
    data = prepare_data(transactions)
    if data.empty:
        print("No valid transaction records found.")
        return

    # Lists, tuples, sets and dictionaries are used for the report data.
    amounts = data["amount"].tolist()
    transaction_types = tuple(data["type"].unique())
    account_numbers = set(data["account_no"].tolist())
    grouped = data.groupby("type")["amount"].sum().to_dict()
    type_frequency = {kind: sum(1 for value in data["type"] if value == kind)
                      for kind in transaction_types}
    large_transactions = [amount for amount in amounts if amount >= np.mean(amounts)]

    # A generator supplies values one at a time to the recursive calculation.
    generated_amounts = list(amount_generator(amounts))
    deposits = grouped.get("Deposit", 0)
    withdrawals = grouped.get("Withdrawal", 0)
    average = np.mean(amounts)
    maximum = np.max(amounts)
    minimum = np.min(amounts)
    standard_deviation = np.std(amounts)
    net_amount = deposits - withdrawals
    outlier_limit = average + standard_deviation
    outliers = data[data["amount"] > outlier_limit]

    print("\nTransaction Summary")
    print(f"Total accounts in transaction file: {len(account_numbers)}")
    print(f"Transaction types: {transaction_types}")
    print(f"Transaction frequency: {type_frequency}")
    print(f"Average amount: Rs. {average:.2f}")
    print(f"Maximum amount: Rs. {maximum:.2f}")
    print(f"Minimum amount: Rs. {minimum:.2f}")
    print(f"Standard deviation: Rs. {standard_deviation:.2f}")
    print(f"Total deposits: Rs. {deposits:.2f}")
    print(f"Total withdrawals: Rs. {withdrawals:.2f}")
    print(f"Number of transactions: {len(data)}")
    print(f"Net transaction amount: Rs. {net_amount:.2f}")
    print(f"Recursive sum: Rs. {recursive_sum(generated_amounts):.2f}")
    print(f"Transactions at or above average: {len(large_transactions)}")
    print(f"Outlier transactions: {len(outliers)}")

    monthly = data.groupby(["month", "type"])["amount"].sum()
    insights = [
        "Bank Account Simulator - Transaction Insights",
        f"Valid transactions analysed: {len(data)}",
        f"Accounts represented: {len(account_numbers)}",
        f"Total deposits: Rs. {deposits:.2f}",
        f"Total withdrawals: Rs. {withdrawals:.2f}",
        f"Net transaction amount: Rs. {net_amount:.2f}",
        f"Average transaction: Rs. {average:.2f}",
        f"Highest transaction: Rs. {maximum:.2f}",
        f"Lowest transaction: Rs. {minimum:.2f}",
        f"Outlier threshold (mean + standard deviation): Rs. {outlier_limit:.2f}",
        f"Outlier records: {len(outliers)}",
        f"Monthly groups analysed: {len(monthly)}"
    ]
    os.makedirs("data", exist_ok=True)
    with open(INSIGHTS_FILE, "w", encoding="utf-8") as file:
        file.write("\n".join(insights) + "\n")
    print(f"Insights saved to {INSIGHTS_FILE}")


def create_charts(transactions):
    data = prepare_data(transactions)
    if data.empty:
        print("No valid data available for charts.")
        return

    # Chart 1: balance movement over time.
    balance_data = data.sort_values("date")
    plt.figure()
    plt.plot(balance_data["date"], balance_data["balance"], marker="o")
    plt.title("Account Balance Over Time")
    plt.xlabel("Date")
    plt.ylabel("Balance (Rs.)")
    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.show()

    # Chart 2: deposits and withdrawals grouped by month.
    monthly = data[data["type"].isin(["Deposit", "Withdrawal"])]
    monthly_totals = monthly.pivot_table(index="month", columns="type", values="amount",
                                         aggfunc="sum", fill_value=0)
    plt.figure()
    monthly_totals.plot(kind="bar", ax=plt.gca())
    plt.title("Deposits vs Withdrawals per Month")
    plt.xlabel("Month")
    plt.ylabel("Amount (Rs.)")
    plt.tight_layout()
    plt.show()

    # Chart 3: transaction amounts and NumPy outlier limit.
    amounts = data["amount"].to_numpy()
    limit = np.mean(amounts) + np.std(amounts)
    plt.figure()
    plt.hist(amounts, bins=10)
    plt.axvline(limit, linestyle="--", label="Outlier limit")
    plt.title("Transaction Amounts and Outlier Limit")
    plt.xlabel("Amount (Rs.)")
    plt.ylabel("Frequency")
    plt.legend()
    plt.tight_layout()
    plt.show()
