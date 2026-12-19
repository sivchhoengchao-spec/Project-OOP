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


    '''Handle user choice'''
    def handle_user_choice(self, choice):

        if choice == "1":
            name = input("\nEnter Name: ")
            phone = input("Enter Phone Number: ")
            address = input("Enter Address: ")

            self.account_manager.create_account(
                name, phone, address
            )

        elif choice == "2":
            self.account_manager.display_all_accounts()

        elif choice == "3":
            print("\nSearch account selected")
            account_number = input("Enter Account Number: ")
            
            self.account_manager.search_by_account_number(account_number)

        elif choice == "4":
            account_number = input("\nEnter Account Number: ")

            # Check account first
            account = self.account_manager.bank.find_account(account_number)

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

        elif choice == "5":
            account_number = input("\nEnter Account Number: ")

            self.account_manager.delete_account(account_number)

        elif choice == "6":

            account_number = input("\nAccount Number: ")

            try:
                amount = float(input("Amount: "))
            except ValueError:
                print("Invalid amount!")
                return

            self.transaction_manager.deposit(
                account_number, amount
            )

        elif choice == "7":
            account_number = input("\nAccount Number: ")

            try:
                amount = float(input("Amount: "))
            except ValueError:
                print("Invalid amount!")
                return

            self.transaction_manager.withdraw(
                account_number, amount
                )

        elif choice == "8":
            sender = input("\nFrom Account: ")
            receiver = input("To Account: ")
            
            try:
                amount = float(input("Amount: "))
            except ValueError:
                print("Invalid amount!")
                return

            self.transaction_manager.transfer( sender, receiver, amount )
        
        elif choice == "9":
            account_number = input("\nAccount Number: ")

            balance = self.transaction_manager.check_balance(account_number)

            print("Balance:", balance)

        elif choice == "10":
            account_number = input("\nAccount Number: ")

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
            print("Invalid choice! Please try again.")

    # Run the banking system
    def run(self):

        while self.running:

            self.show_menu()

            choice = input("Choose operation: ").strip()

            self.handle_user_choice(choice)
