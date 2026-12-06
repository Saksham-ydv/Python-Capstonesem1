import csv
import os
from datetime import datetime
from models import SavingsAccount, CurrentAccount

DATA_DIR = "data"
ACCOUNTS_FILE = os.path.join(DATA_DIR, "accounts.csv")
TRANSACTIONS_FILE = os.path.join(DATA_DIR, "transactions.csv")


def prepare_files():
    os.makedirs(DATA_DIR, exist_ok=True)

    if not os.path.exists(ACCOUNTS_FILE):
        with open(ACCOUNTS_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["account_no", "name", "account_type", "balance"])

    if not os.path.exists(TRANSACTIONS_FILE):
        with open(TRANSACTIONS_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["date", "account_no", "name", "type", "amount", "balance"])


def load_accounts():
    prepare_files()
    accounts = []

    with open(ACCOUNTS_FILE, "r", newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            account_class = SavingsAccount if row["account_type"] == "Savings Account" else CurrentAccount
            accounts.append(account_class(row["account_no"], row["name"], float(row["balance"])))

    return accounts


def save_accounts(accounts):
    prepare_files()

    with open(ACCOUNTS_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["account_no", "name", "account_type", "balance"])

        for account in accounts:
            writer.writerow([
                account.account_no,
                account.name,
                account.account_type(),
                f"{account.get_balance():.2f}"
            ])


def add_transaction(account, transaction_type, amount):
    prepare_files()

    with open(TRANSACTIONS_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([
            datetime.now().strftime("%Y-%m-%d"),
            account.account_no,
            account.name,
            transaction_type,
            f"{amount:.2f}",
            f"{account.get_balance():.2f}"
        ])


def load_transactions():
    prepare_files()

    with open(TRANSACTIONS_FILE, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))
