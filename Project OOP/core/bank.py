class Bank:

    def __init__(self):
        self.__accounts = {}

        
    def add_account(self, account):
        account_number = account.account_number

        if account_number in self.__accounts:
            return False
        
        self.__accounts[account_number] = account
        return True

    
    def get_all_accounts(self):
        return list(self.__accounts.values())

    
    def find_account(self, account_number):
        return self.__accounts.get(account_number)

    
    def remove_account(self, account_number):
        
        if account_number in self.__accounts:
            del self.__accounts[account_number]
            return True
        
        return False
    
