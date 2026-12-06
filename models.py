class InsufficientBalanceError(Exception):
    pass

class Account:
    def __init__(self, account_no, name, balance=0):
        self.account_no = str(account_no)
        self.name = name
        self._balance = float(balance)

    @property
    def balance(self):
        return self._balance

    @property
    def account_type(self):
        return self.__class__.__name__.replace("Account", "")

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")
        self._balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")
        if amount > self._balance:
            raise InsufficientBalanceError("Not enough balance for this withdrawal.")
        self._balance -= amount

class SavingsAccount(Account):
    def __init__(self, account_no, name, balance=0):
        super().__init__(account_no, name, balance)

class CurrentAccount(Account):
    def __init__(self, account_no, name, balance=0):
        super().__init__(account_no, name, balance)
