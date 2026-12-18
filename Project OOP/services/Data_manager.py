import json
from pathlib import Path

    
from models.bank_account import BankAccount
from models.customer import Customer
from pathlib import Path
import json

class data_manager:

    def __init__(self, bank, transaction_manager):
        self.bank = bank
        self.transaction_manager = transaction_manager

        BASE_DIR = Path(__file__).resolve().parent.parent
        self.accounts_file = BASE_DIR / "accounts.json"

    # Load data

    def DataManager_load_data(self):

        print("File location:", self.accounts_file)

        try:
            with open(self.accounts_file, "r") as file:
                data = json.load(file)

            print("JSON data:", data)

            for item in data:
                customer = Customer(
                    customer_id=item["customer"]["customer_id"],
                    name=item["customer"]["name"],
                    phone=item["customer"]["phone"],
                    address=item["customer"]["address"]
                )

                account = BankAccount(
                    account_number=item["account_number"],
                    customer=customer,
                    balance=item["balance"]
                )

                self.bank.add_account(account)

            print("Total loaded:", len(self.bank.get_all_accounts()))

        except FileNotFoundError:
            print("File not found!")

        except json.JSONDecodeError:
            print("JSON file is empty or invalid!")
        # Save data
    def DataManager_save_data(self):

        accounts_data = []

        for account in self.bank.get_all_accounts():

            account_data = {
                "account_number": account.account_number,
                "balance": str(account.balance),

                "customer": {
                    "customer_id": account.customer.customer_id,
                    "name": account.customer.name,
                    "phone": account.customer.phone,
                    "address": account.customer.address
                }
            }

            accounts_data.append(account_data)

        with open(self.accounts_file, "w") as file:
            json.dump(accounts_data, file, indent=4)

        print("Data saved successfully!")

