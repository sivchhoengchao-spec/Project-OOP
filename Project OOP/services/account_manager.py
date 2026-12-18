from models.customer import Customer
from models.bank_account import BankAccount

class AccountManager:
    def __init__(self, bank):
        self.bank = bank
        self.__account_counter = 1000000001
    def generate_account_number(self):
        while True:
            account_number = str(self.__account_counter)
            self.__account_counter += 1

            if self.bank.find_account(account_number) is None:
                return account_number

    # Create a new account
    def create_account(self, name, phone, address):
        account_number = self.generate_account_number()

        # Create Customer object
        customer_id = "CUS" + account_number

        customer = Customer(
            customer_id,
            name,
            phone,
            address
        )

        # Create BankAccount object
        account = BankAccount(
            account_number,
            customer
        )

        # Add account to Bank
        success = self.bank.add_account(account)

        if success:
            return account

        return None

    # Display all accounts
    def display_all_accounts(self):
        accounts = self.bank.get_all_accounts()

        if not accounts:
            print("No accounts found.")
            return

        for account in accounts:
            print("-------------------------")
            print("Account Number:", account.account_number)
            print("Customer Name:", account.customer.name)
            print("Phone:", account.customer.phone)
            print("Address:", account.customer.address)

       
    "Search by account number"
    def search_by_account_number(self, account_number):

        account = self.bank.find_account(account_number)

        if account:
            print("Account Number:", account.account_number)
            print("Customer Name:", account.customer.name)
            print("Phone:", account.customer.phone)
            print("Address:", account.customer.address)
        else:
            print("Account not found!")


    "Search by customer name"
    def search_by_customer_name(self, name):

        accounts = self.bank.get_all_accounts()

        results = []

        for account in accounts:

            if name.lower() in account.customer.name.lower():
                results.append(account)

        return results

    # Update customer information
    def update_customer_info(
        self,
        account_number,
        name=None,
        phone=None,
        address=None
    ):

        account = self.bank.find_account(account_number)

        if account is None:
            print("account is not fuound")
            return False

        account.customer.update_information(
            name=name,
            phone=phone,
            address=address
        )

        return True

    # Delete account
    def delete_account(self, account_number):

        return self.bank.remove_account(account_number)

from core.bank import Bank
from models.bank_account import BankAccount

