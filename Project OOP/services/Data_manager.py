
import json
from pathlib import Path

from models.bank_account import BankAccount
from models.customer import Customer

class data_manager:

    def __init__(self, bank, transaction_manager=None):

        self.bank = bank
        self.transaction_manager = transaction_manager

        # Get Project Root Folder
        BASE_DIR = Path(__file__).resolve().parent.parent

        # Connect to data/accounts.json
        self.accounts_file = BASE_DIR / "data" / "accounts.json"

        print("JSON File Path:", self.accounts_file)

        if not self.accounts_file.exists():
            raise FileNotFoundError(
                f"accounts.json not found: {self.accounts_file}"
            )

    # Load Data
    def DataManager_load_data(self):

        print("\nLoading account data...")

        try:
            with open(self.accounts_file, "r", encoding="utf-8") as file:
                data = json.load(file)

            if not isinstance(data, list):
                raise ValueError("JSON data must be a list!")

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

            print("Data loaded successfully!")
            print("Total accounts:", len(self.bank.get_all_accounts()))

        except json.JSONDecodeError:
            print("JSON file is empty or invalid!")

        except KeyError as error:
            print("Missing JSON field:", error)

        except (ValueError, TypeError) as error:
            print("Invalid data:", error)

        except OSError as error:
            print("File error:", error)

    # Save Data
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

        try:
            with open(self.accounts_file, "w", encoding="utf-8") as file:

                json.dump(
                    accounts_data,
                    file,
                    indent=4,
                    ensure_ascii=False
                )

            print("Data saved successfully!")
            print("Saved location:", self.accounts_file)

        except OSError as error:
            print("Error saving data:", error)
