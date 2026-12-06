import csv
import os

os.makedirs("data", exist_ok=True)

names = [
    "zishan", "Aarav", "Riya", "Kabir", "Anaya", "Vivaan", "Meera", "Arjun",
    "Ishita", "Reyansh", "Diya", "Aditya", "Sara", "Krish", "Myra", "Dev",
    "Aanya", "Rohan", "Kiara", "Yash", "Nisha", "Rahul", "Tara", "Aman",
    "Ira", "Kunal", "Pihu", "Manav", "Sana", "Dhruv"
]

accounts = []
transactions = []

for index, name in enumerate(names):
    account_no = str(2001 + index)
    account_type = "Savings Account" if index % 2 == 0 else "Current Account"

    if index == 0:
        opening_balance = 10000.0
        deposit = 500.0
        withdrawal = 3000.0
    else:
        opening_balance = float(3000 + index * 100)
        deposit = float(200 + (index * 37) % 800)
        withdrawal = float(50 + (index * 19) % 300)

    after_deposit = opening_balance + deposit
    final_balance = after_deposit - withdrawal
    accounts.append([account_no, name, account_type, f"{final_balance:.2f}"])

    month_one = index % 6 + 1
    month_two = month_one + 1 if month_one < 12 else 1
    deposit_date = f"2026-{month_one:02d}-{(index % 20) + 1:02d}"
    withdrawal_date = f"2026-{month_two:02d}-{(index % 20) + 5:02d}"

    transactions.append([
        deposit_date, account_no, name, "Deposit",
        f"{deposit:.2f}", f"{after_deposit:.2f}"
    ])
    transactions.append([
        withdrawal_date, account_no, name, "Withdrawal",
        f"{withdrawal:.2f}", f"{final_balance:.2f}"
    ])

with open("data/accounts.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["account_no", "name", "account_type", "balance"])
    writer.writerows(accounts)

with open("data/transactions.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["date", "account_no", "name", "type", "amount", "balance"])
    writer.writerows(transactions)

with open("data/sample_transactions.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["date", "account_no", "name", "type", "amount", "balance"])
    writer.writerows(transactions)

print(f"Created {len(accounts)} sample accounts and {len(transactions)} transactions.")
