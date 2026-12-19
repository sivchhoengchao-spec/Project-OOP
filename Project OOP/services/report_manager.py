
class ReportManager:

    def __init__(self, bank, transaction_manager):
        self.bank = bank
        self.transaction_manager = transaction_manager

    # Display transaction history
    def view_transaction_history(self, account_number):

        account = self.bank.find_account(account_number)

        if account is None:
            print("Account not found.")
            return

        transactions = self.transaction_manager.get_transaction_history(
            account_number
        )

        print("\n===== TRANSACTION HISTORY =====")
        print("Account Number:", account_number)
        print("----------------------------------------")

        if not transactions:
            print("No transaction history found.")
            return

        for transaction in transactions:
            transaction.display()
            print("----------------------------------------")

    # Sort accounts by customer name
    def sort_by_name(self):

        accounts = self.bank.get_all_accounts()

        return sorted(
            accounts,
            key=lambda account: account.customer.name.lower()
        )

    # Sort accounts by balance
    def sort_by_balance(self, descending=False):

        accounts = self.bank.get_all_accounts()

        return sorted(
            accounts,
            key=lambda account: account.balance,
            reverse=descending
        )

    # Display sorted accounts
    def display_sorted_accounts(self, accounts):

        print("\n===== SORTED ACCOUNTS =====")
        print("=" * 65)

        print(
            f"{'Account Number':<18}"
            f"{'Customer Name':<20}"
            f"{'Balance':>15}"
        )

        print("=" * 65)

        for account in accounts:
            print(
                f"{account.account_number:<18}"
                f"{account.customer.name:<20}"
                f"{account.balance:>15,.2f}"
            )

        print("=" * 65)
