# Bank Management System

**Subject:** Programming for Problem Solving using Python  
**Programme:** B.Tech – Computer Science Engineering  
**University:** K.R. Mangalam University, Gurugram, Haryana  
**Programming language:** Python  
**Libraries:** Pandas, NumPy, Matplotlib and CSV

## Project Abstract

The Bank Management System is a menu-driven Python application for basic banking operations. It supports savings and current account creation, deposits, withdrawals, balance enquiry, account listing and transaction analysis. Account and transaction records are stored in CSV files. The project uses object-oriented programming and applies Pandas, NumPy and Matplotlib to clean, analyse and visualize sample transaction data. It is an educational project and is not intended for real banking use.

## 1. Introduction and Problem Statement

Keeping track of account balances and transactions manually can be inconvenient. This project demonstrates how a modular Python program can manage sample accounts, validate transactions, save records between runs and provide a summary of transaction activity.

## 2. Objectives

- Create savings and current accounts.
- Accept deposits and withdrawals with amount and balance validation.
- Display account details and current balances.
- Store account and transaction records in CSV files.
- Calculate descriptive statistics from transaction data.
- Display three charts using Matplotlib.
- Demonstrate Python fundamentals, data structures, functions and object-oriented programming.

## 3. Main Features

| Menu option | Description |
|---|---|
| Create Account | Creates a savings or current account after validating the details |
| Deposit Money | Adds a positive amount and records the transaction |
| Withdraw Money | Checks the amount and available balance before withdrawal |
| Check Balance | Displays account holder, account type and current balance |
| Display Accounts | Lists saved accounts, sorted by balance |
| Analyze Transactions | Cleans transaction records, prints statistics and displays charts |
| Exit | Closes the application |

## 4. System Design and Program Flow

The program loads account records from the CSV file and displays a menu. The selected operation is handled using account objects and storage functions. After an operation, the menu appears again until the user selects Exit. The analysis option reads transaction records, prepares the data, calculates statistics, saves an insights file and displays three charts.

## 5. Module Structure

| File | Responsibility |
|---|---|
| main.py | Menu, input validation and banking operations |
| models.py | Account classes and custom insufficient-balance exception |
| storage.py | Reading and writing account and transaction CSV files |
| analysis.py | Data cleaning, statistics, insights and charts |
| generate_data.py | Creates the sample dataset |
| data/accounts.csv | Stores 30 sample account records |
| data/transactions.csv | Stores 60 sample transaction records |

## 6. Class Design

```text
                  Account
       ----------------------------
       account_no, name, __balance
       deposit(), withdraw()
       get_balance(), account_type()
                 /       \
                /         \
      SavingsAccount   CurrentAccount
       account_type()   account_type()

       InsufficientBalanceError
          (custom exception)
```

The Account class stores the balance in the private-style attribute `__balance`. SavingsAccount and CurrentAccount inherit from Account and override `account_type()`. A custom InsufficientBalanceError is raised if a withdrawal is greater than the available balance.

## 7. Python Concepts Used

- **Classes and objects:** account objects represent individual accounts.
- **Encapsulation:** the balance is stored in `__balance` and accessed through `get_balance()`.
- **Inheritance:** savings and current account classes inherit from Account.
- **Polymorphism:** the subclasses provide their own `account_type()` method.
- **Exception handling:** ValueError and InsufficientBalanceError handle invalid operations.
- **Functions and modules:** tasks are divided across separate Python files.
- **Data structures:** lists, tuples, sets and dictionaries are used in the analysis.
- **Recursion:** `recursive_sum()` adds the transaction amounts.
- **Generator:** `amount_generator()` yields transaction amounts one at a time.
- **Lambda and sorting:** accounts are sorted by balance using a lambda key.
- **CSV file handling:** account and transaction records are saved in CSV files.
- **Pandas:** removes duplicate/incomplete rows, converts data types and groups transactions.
- **NumPy:** calculates mean, maximum, minimum and standard deviation.
- **Matplotlib:** creates line, bar and histogram charts.

## 8. Data Analysis and Results

The sample data generator creates 30 fictional accounts and 60 transactions: one deposit and one withdrawal for each account. The analysis removes duplicate and incomplete rows, converts the amount and balance columns to numeric values, removes invalid amounts, parses dates and groups the records by month and transaction type.

### Results from the included sample dataset

| Metric | Result |
|---|---:|
| Accounts represented in transactions | 30 |
| Valid transactions analysed | 60 |
| Total deposits | Rs. 15,995.00 |
| Total withdrawals | Rs. 8,515.00 |
| Net transaction amount | Rs. 7,480.00 |
| Average transaction amount | Rs. 408.50 |
| Maximum transaction | Rs. 3,000.00 |
| Minimum transaction | Rs. 54.00 |
| Standard deviation (NumPy population standard deviation) | Rs. 413.66 |
| Outlier threshold (mean + standard deviation) | Rs. 822.16 |
| Transactions above outlier threshold | 6 |

The net transaction amount is calculated as total deposits minus total withdrawals. For this sample dataset, deposits exceed withdrawals by Rs. 7,480.

### Charts generated by the program

1. **Account Balance Over Time:** a line chart of recorded balances ordered by transaction date.
2. **Deposits vs Withdrawals per Month:** a bar chart comparing monthly totals for the two transaction types.
3. **Transaction Amounts and Outlier Limit:** a histogram of transaction amounts with the mean-plus-standard-deviation threshold marked.

The analysis also saves a text summary to `data/insights.txt`.

## 9. Demonstration Example

The first sample account is account number 2001.

| Step | Operation | Balance |
|---|---|---:|
| 1 | Opening balance | Rs. 10,000.00 |
| 2 | Deposit Rs. 500 | Rs. 10,500.00 |
| 3 | Withdraw Rs. 3,000 | Rs. 7,500.00 |

This two-transaction example is a demonstration of one account. It is separate from the full sample dataset of 60 transactions used by the analysis option.

## 10. Testing and Validation

The program includes checks for invalid menu choices, empty or duplicate account numbers, empty names, invalid or negative opening balances, non-positive deposits/withdrawals, unknown account numbers and withdrawals greater than the available balance. The included sample data can be regenerated by running `python generate_data.py`.

For submission evidence, run the program locally and capture screenshots of the menu, account operations, transaction summary and charts. Screenshots should show the current version of the program.

## 11. Conclusion and Future Scope

The project combines Python fundamentals, data structures, functions, object-oriented programming, exception handling, CSV file handling and basic data analysis in one application. Possible future improvements include user authentication, database integration, account statements, automated backups and a graphical interface. Real banking systems require security, auditing and regulatory controls beyond the scope of this educational project.
