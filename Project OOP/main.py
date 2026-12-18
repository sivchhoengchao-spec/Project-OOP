
from core.bank import Bank
from services.account_manager import AccountManager
from services.transaction_manager import TransactionManager
from services.report_manager import ReportManager
from services.Data_manager import data_manager
from core.bank_system import BankSystem


def main():

    # Step 1: Create Bank object
    bank = Bank()

    # Step 2: Create Manager objects
    account_manager = AccountManager(bank)

    transaction_manager = TransactionManager(bank)

    report_manager = ReportManager(
        bank,
        transaction_manager
    )

    # Step 3: Create DataManager object
    data_manager_obj = data_manager(
        bank,
        transaction_manager
    )

    # Step 4: Load saved data
    data_manager_obj.DataManager_load_data()

    # Step 5: Create BankSystem object
    bank_system = BankSystem(
        account_manager,
        transaction_manager,
        report_manager,
        data_manager_obj
    )

    # Step 6: Run banking system
    try:
        bank_system.run()

    except KeyboardInterrupt:
        print("\nProgram interrupted.")

    finally:
        # Step 7: Save data before closing
        data_manager_obj.DataManager_save_data()


if __name__ == "__main__":
    main()
