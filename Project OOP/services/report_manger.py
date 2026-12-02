import json
import os

class ReportManager:

    def __init__(self, bank, transaction_manager):
        self.bank = bank
        self.transaction_manager = transaction_manager

    def view_transaction_history(self, account_number):

        "Step 1: Find the account"
        account = self.find_account(account_number)

        if account is None:
            print("Account not found.")
            return

        "Get the transaction history"
        transactions = self.transaction_manager.get_transaction_history(account_number)

        
        "Display the transaction history"

        for transaction in transactions:
            print("Transaction ID:", transaction["id"])
            print("Date:", transaction["date"])
            print("Type:", transaction["type"])
            print("Amount:", transaction["amount"])

    def sort_by_name(self):

        "sort the accounts by customer name"
        return self.accounts.sort(key=lambda account: account.customer_name)

    def sorted_by_balance(self,accident = False):

        "sort the accounts by balance"
        return self.accounts.sort(key=lambda account: account.balance, reverse=accident)

    def display_sorted_accounts(self, accounts):

        "Display the sorted accounts"
        for account in accounts:
            print("Account Number:", account.account_number)
            print("Customer Name:", account.customer_name)
            print("Balance:", account.balance)
            print("------------------------")

    def DataManager_load_data(self):

        "load the data from the JSON file"
        try:

            with open("accounts.json", "r") as file:
                data = json.load(file)
            
            return data

        except FileNotFoundError:
            print("File not found.")
            return []

    def DataManager_save_data(self):

        "save the data to the JSON file"
        if os.path.exists("accounts.json"):
            with open("accounts.json", "w") as file:
                json.dump(self.accounts, file, indent=4)