from models.transaction import Transaction

from datetime import date
from datetime import datetime

class TransactionManager:

    def __init__(self, bank):
        self.bank = bank
        self.transactions = []
        self.transaction_id = 1
        self.date = date.today()


    # Get current date and time
    def get_current_date(self):
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


    # Deposit
    def deposit(self, account_number, amount):
        account = self.bank.find_account(account_number)

        if account is None:
            print("Account not found!")
            return

        try:
            amount = float(amount)

        except (ValueError, TypeError):
            print("Please enter a valid number!")
            return

        if amount <= 0:
            print("Invalid deposit amount!")
            return

        account.deposit(amount)

        transaction = Transaction(
            self.transaction_id,
            "Deposit",
            amount,
            self.get_current_date(),
            "Money deposited"
        )

        self.transactions.append(transaction)
        self.transaction_id += 1

        print("Deposit successful!")

    # Withdraw
    def withdraw(self, account_number, amount):
        account = self.bank.find_account(account_number)

        if account is None:
            print("Account not found!")
            return

        try:
            amount = float(amount)

        except (ValueError, TypeError):
            print("Invalid amount!")
            return

        if amount <= 0:
            print("Invalid withdrawal amount!")
            return

        if account.balance < amount:
            print("Insufficient balance!")
            return

        account.withdraw(amount)

        transaction = Transaction(
            self.transaction_id,
            "Withdraw",
            amount,
            self.get_current_date(),
            "Money withdrawn"
        )

        self.transactions.append(transaction)
        self.transaction_id += 1

        print("Withdrawal successful!")

    # Transfer
    def transfer(self, from_account, to_account, amount):

        sender = self.bank.find_account(from_account)
        receiver = self.bank.find_account(to_account)

        if sender is None or receiver is None:
            print("Account not found!")
            return

        try:
            amount = float(amount)

        except (ValueError, TypeError):
            print("Invalid amount!")
            return

        if from_account == to_account:
            print("Cannot transfer to the same account!")
            return

        if amount <= 0:
            print("Invalid transfer amount!")
            return

        if sender.balance < amount:
            print("Insufficient balance!")
            return

        sender.withdraw(amount)
        receiver.deposit(amount)

        transaction1 = Transaction(
            self.transaction_id,
            "Transfer Out",
            amount,
            self.get_current_date(),
            f"Transferred to account {to_account}"
        )

        self.transaction_id += 1

        transaction2 = Transaction(
            self.transaction_id,
            "Transfer In",
            amount,
            self.get_current_date(),
            f"Received from account {from_account}"
        )

        self.transaction_id += 1

        self.transactions.append(transaction1)
        self.transactions.append(transaction2)

        print("Transfer successful!")

    # Check Balance
    def check_balance(self, account_number):
        account = self.bank.find_account(account_number)

        if account is None:
            print("Account not found!")
            return

        return account.balance

    # Get Transaction History
    def get_transaction_history(self, account_number):
        account = self.bank.find_account(account_number)

        if account is None:
            print("Account not found!")
            return

        history = []

        for transaction in self.transactions:
            if transaction.account_number == account_number:
                history.append(transaction)

        return history
