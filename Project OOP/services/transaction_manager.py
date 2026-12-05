
from pathlib import Path
import sys
project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

from models.transaction import Transaction
import pandas as pd

'''Transaction Manager'''
class TransactionManager:
    def __init__(self, bank):
        self.bank = bank
        self.transactions = []
        self.transaction_id = 1


    '''Deposit'''
    def deposit(self, account_number, amount):
        account = self.bank.find_account(account_number)

        if account is None:
            print("Account not found!")
            return

        if amount <= 0:
            print("Invalid deposit amount")
            return

        account.deposit(amount)

        transaction = Transaction(self.transaction_id, "Deposit", 
                        amount, self.date,"Money deposited")
        
        self.transactions.append(transaction)
        self.transaction_id += 1
        print("Deposit successful")


    '''Withdraw'''
    def withdraw(self, account_number, amount):
        account = self.bank.find_account(account_number)

        if account is None:
            print("Account not found!")
            return

        if amount <= 0:
            print("Invalid withdrawal amount!")
            return

        if account.balance < amount:
            print("Insufficient balance")
            return

        account.withdraw(amount)

        transaction = Transaction(self.transaction_id, "Withdraw", 
                        amount, self.date,"Money withdrawn")
        
        self.transactions.append(transaction)
        self.transaction_id += 1
        print("Withdrawal successful!")

    "Transfer"
    def transfer(self, from_account, to_account, amount):
        sender = self.bank.find_account(from_account)
        receiver = self.bank.find_account(to_account)

        if sender is None or receiver is None:
            print("Account not found!")
            return

        if amount <= 0:
            print("Invalid transfer amount!")
            return

        if sender.balance < amount:
            print("Insufficient balance!")
            return

        sender.withdraw(amount)
        receiver.deposit(amount)

        transaction1 = Transaction(self.transaction_id, "Transfer Out", 
                        amount, self.date, f"Transferred to account {to_account}")

        transaction2 = Transaction(self.transaction_id, "Transfer In", 
                        amount, self.date, f"Recerived from account {from_account}")
        
        self.transactions.append(transaction1)
        self.transactions.append(transaction2)
        self.transaction_id += 1
        print("Transfer successful!")


    '''Check Balance'''
    def check_balance(self, account_number):
        account = self.bank.find_account(account_number)

        if account is None:
            print("Account not found")
            return

        print("Account Number:", account_number)
        print(f"Current Balance: ${account.balance}")


    '''Get Transaction History'''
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