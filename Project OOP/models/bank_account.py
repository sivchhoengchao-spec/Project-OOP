class BankAccount:
    
    def __init__(self, account_number, customer, balance=0):
        self.account_number = account_number
        self.customer = customer
        self.balance = float(str(balance))

    @staticmethod
    def _to_amount(amount):

        try:
            amount = float(str(amount))
        except ValueError:
            raise ValueError("Amount must be a number.")
        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")
        return amount

    def deposit(self, amount):
        self.balance += self._to_amount(amount)
        return self.balance

    def withdraw(self, amount):
        amount = self._to_amount(amount)

        if amount > self.balance:
            raise ValueError("Insufficient funds.")
        
        self.balance -= amount
        return self.balance

    def check_balance(self):
        return self.balance