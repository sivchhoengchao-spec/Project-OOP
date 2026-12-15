from services.account_manager import AccountManager
from services.transaction_manager import TransactionManager
from services.report_manager import ReportManager
from services.Data_manager import Data_manager

class BankSytem:

    def __init__(self, account_manager,transaction_manager , report_manager ):

        self.account_manager = account_manager
        self.transaction_manager = transaction_manager
        self.report_manager = report_manager

        self.running = True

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


    def handle_user_choice(self, choice):

        if choice == "1":
            name = input("Enter name: ")
            phone = input("Enter phone: ")
            address = input("Enter address: ")

            self.account_manager.create_account(
                name, phone, address
            )

        elif choice == "2":
            self.account_manager.display_all_accounts()

        elif choice == "6":
            account_number = input("Account number: ")
            amount = input("Amount: ")

            self.transaction_manager.deposit(
                account_number, amount
            )

        elif choice == "7":
            account_number = input("Account number: ")
            amount = input("Amount: ")

            self.transaction_manager.withdraw (account_number, amount )

        elif choice == "8":
            sender = input("From account: ")
            receiver = input("To account: ")
            amount = input("Amount: ")

            self.transaction_manager.transfer( sender, receiver, amount )

        elif choice == "9":
            account_number = input("Account number: ")

            balance = self.transaction_manager.check_balance(account_number)

            print("Balance:", balance)

        elif choice == "10":
            account_number = input("Account number: ")

            self.report_manager.view_transaction_history(account_number)

        elif choice == "11":
            accounts = self.report_manager.sort_by_name()

            self.report_manager.display_sorted_accounts(accounts)

        elif choice == "12":
            accounts = self.report_manager.sort_by_balance(descending=True)

            self.report_manager.display_sorted_accounts(accounts)

        elif choice == "0":
            self.running = False
            print("Thank you for using our Bank System!")

        else:
            print("Invalid choice!")

    def run(self):

        while self.running:

            self.show_menu()

            choice = input("Choose operation: ")

            self.handle_user_choice(choice)
