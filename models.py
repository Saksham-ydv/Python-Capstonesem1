class InsufficientBalanceError(Exception):
    pass


class Account:
    def __init__(self, account_no, name, balance=0):
        self.account_no = str(account_no)
        self.name = name
        self.__balance = float(balance)

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")
        self.__balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")
        if amount > self.__balance:
            raise InsufficientBalanceError("Insufficient balance.")
        self.__balance -= amount

    def get_balance(self):
        return self.__balance

    def account_type(self):
        return "Account"


class SavingsAccount(Account):
    def account_type(self):
        return "Savings Account"


class CurrentAccount(Account):
    def account_type(self):
        return "Current Account"
