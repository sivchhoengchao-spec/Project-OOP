from core.bank import Bank

from models.customer import Customer
from models.bank_account import BankAccount
from models.transaction import Transaction

from services.Data_manager import data_manager
from services.account_manager import AccountManager
from services.transaction_manager import TransactionManager
from services.report_manager import ReportManager

class BankSystem:

    def __init__(self, account_manager, transaction_manager,
                 report_manager, data_manager):

        self.account_manager = account_manager
        self.transaction_manager = transaction_manager
        self.report_manager = report_manager
        self.data_manager = data_manager
        self.running = True

    # Display menu
    def show_menu(self):

        print("\n===== BANK MANAGEMENT SYSTEM =====")
        print("1. Create Account")
        print("2. Display All Accounts")
        print("3. Search Account")
        print("4. Update Customer Information")
        print("5. Delete Account")
        print("6. Deposit")
        print("7. Withdraw")
        print("8. Transfer")
        print("9. Check Balance")
        print("10. Transaction History")
        print("11. Sort by Name")
        print("12. Sort by Balance")
        print("0. Exit")

    # Get valid amount
    def get_amount(self):

        try:
            amount = float(input("Amount: "))

            if amount <= 0:
                print("Amount must be greater than zero!")
                return None

            return amount

        except ValueError:
            print("Invalid amount!")
            return None

    # Handle user choice
    def handle_user_choice(self, choice):

        # 1. Create Account
        if choice == "1":

            name = input("\nEnter Name: ")
            phone = input("Enter Phone Number: ")
            address = input("Enter Address: ")

            self.account_manager.create_account(
                name, phone, address
            )

        # 2. Display All Accounts
        elif choice == "2":

            self.account_manager.display_all_accounts()

        # 3. Search Account
        elif choice == "3":

            account_number = input("\nEnter Account Number: ")

            self.account_manager.search_by_account_number(
                account_number
            )

        # 4. Update Customer Information
        elif choice == "4":

            account_number = input("\nEnter Account Number: ")

            account = self.account_manager.bank.find_account(
                account_number
            )

            if account is None:
                print("Account not found!")

            else:
                print("Account found!")

                name = input("Enter New Name: ")
                phone = input("Enter New Phone Number: ")
                address = input("Enter New Address: ")

                self.account_manager.update_customer_info(
                    account_number, name, phone, address
                )

        # 5. Delete Account
        elif choice == "5":

            account_number = input("\nEnter Account Number: ")

            self.account_manager.delete_account(account_number)

        # 6. Deposit
        elif choice == "6":

            account_number = input("\nAccount Number: ")
            amount = self.get_amount()

            if amount is not None:
                self.transaction_manager.deposit(
                    account_number, amount
                )

        # 7. Withdraw
        elif choice == "7":

            account_number = input("\nAccount Number: ")
            amount = self.get_amount()

            if amount is not None:
                self.transaction_manager.withdraw(
                    account_number, amount
                )

        # 8. Transfer
        elif choice == "8":

            sender = input("\nFrom Account: ")
            receiver = input("To Account: ")
            amount = self.get_amount()

            if amount is not None:
                self.transaction_manager.transfer(
                    sender, receiver, amount
                )

        # 9. Check Balance
        elif choice == "9":

            account_number = input("\nAccount Number: ")

            balance = self.transaction_manager.check_balance(
                account_number
            )

            if balance is None:
                print("Account not found!")
            else:
                print("Balance:", balance)

        # 10. Transaction History
        elif choice == "10":

            account_number = input("\nAccount Number: ")

            self.report_manager.view_transaction_history(
                account_number
            )

        # 11. Sort by Name
        elif choice == "11":

            accounts = self.report_manager.sort_by_name()

            self.report_manager.display_sorted_accounts(
                accounts
            )

        # 12. Sort by Balance
        elif choice == "12":

            accounts = self.report_manager.sort_by_balance(
                descending=True
            )

            self.report_manager.display_sorted_accounts(
                accounts
            )

        # 0. Exit
        elif choice == "0":

            self.data_manager.DataManager_save_data()

            self.running = False

            print("\nThank you for using our Bank System!")

        else:

            print("Invalid choice! Please try again.")

    # Run banking system
    def run(self):

        while self.running:

            self.show_menu()

            choice = input("\nChoose operation: ").strip()

            self.handle_user_choice(choice)


# ==================================
# MAIN PROGRAM
# ==================================

if __name__ == "__main__":

    # Create Bank object
    bank = Bank()

    # Create Data Manager
    data_manager_obj = data_manager(bank)

    # Load existing account data
    data_manager_obj.DataManager_load_data()

    # Create Account Manager
    account_manager = AccountManager(bank)

    # Create Transaction Manager
    transaction_manager = TransactionManager(
        bank, data_manager_obj
    )

    # Create Report Manager
    report_manager = ReportManager(
        bank, transaction_manager
    )

    # Create Bank System
    system = BankSystem(
        account_manager,
        transaction_manager,
        report_manager,
        data_manager_obj
    )

    # Start system
    system.run()