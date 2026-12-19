
from models.transaction import Transaction

from datetime import datetime
from pathlib import Path
import json


class TransactionManager:

    def __init__(self, bank):

        self.bank = bank
        self.transactions = []
        self.transaction_id = 1

        BASE_DIR = Path(__file__).resolve().parent.parent
        self.transactions_file = BASE_DIR / "data" / "transactions.json"

        # Create JSON file if it does not exist
        self.transactions_file.parent.mkdir(
            parents=True, exist_ok=True
        )

        if not self.transactions_file.exists():
            self.transactions_file.write_text(
                "[]", encoding="utf-8"
            )

        # Load old transaction history
        self.load_transactions()

    # Get current date and time
    def get_current_date(self):
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Load transactions from JSON
    def load_transactions(self):

        try:
            with open(self.transactions_file, "r", encoding="utf-8") as file:
                data = json.load(file)

            self.transactions = []

            for item in data:
                transaction = Transaction(
                    item["transaction_id"],
                    item["account_number"],
                    item["transaction_type"],
                    float(item["amount"]),
                    item["date"],
                    item["description"]
                )

                self.transactions.append(transaction)

            if self.transactions:
                self.transaction_id = max(
                    int(t.transaction_id)
                    for t in self.transactions
                ) + 1

            print("Transaction history loaded successfully!")

        except (json.JSONDecodeError, KeyError, ValueError) as error:
            print("Error loading transaction history:", error)

    # Save transactions to JSON
    def save_transactions(self):

        data = []

        for transaction in self.transactions:

            data.append({
                "transaction_id": transaction.transaction_id,
                "account_number": transaction.account_number,
                "transaction_type": transaction.transaction_type,
                "amount": transaction.amount,
                "date": transaction.date,
                "description": transaction.description
            })

        try:
            with open(self.transactions_file, "w", encoding="utf-8") as file:
                json.dump(data, file, indent=4, ensure_ascii=False)

        except OSError as error:
            print("Error saving transactions:", error)

    # Add transaction and save immediately
    def add_transaction(self, transaction):

        self.transactions.append(transaction)
        self.transaction_id += 1
        self.save_transactions()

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
            account_number,
            "Deposit",
            amount,
            self.get_current_date(),
            "Money deposited"
        )

        self.add_transaction(transaction)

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
            account_number,
            "Withdraw",
            amount,
            self.get_current_date(),
            "Money withdrawn"
        )

        self.add_transaction(transaction)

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

        # Transfer Out
        transaction1 = Transaction(
            self.transaction_id,
            from_account,
            "Transfer Out",
            amount,
            self.get_current_date(),
            f"Transferred to account {to_account}"
        )

        self.add_transaction(transaction1)

        # Transfer In
        transaction2 = Transaction(
            self.transaction_id,
            to_account,
            "Transfer In",
            amount,
            self.get_current_date(),
            f"Received from account {from_account}"
        )

        self.add_transaction(transaction2)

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

        history = []

        for transaction in self.transactions:

            print("DEBUG:", vars(transaction))

            if getattr(transaction, "account_number", None) == account_number:
                history.append(transaction)

        return history
