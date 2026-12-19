from models.bank_account import BankAccount

'''Transaction Class'''
class Transaction:

    def __init__(self, transaction_id, transaction_type, 
                 amount, date, description=""):
       
        self.transaction_id = transaction_id
        self.transaction_type = transaction_type
        self.amount = amount
        self.date = date
        self.description = description


    def display(self):
        print("Transaction ID:", self.transaction_id)
        print("Transaction Type:", self.transaction_type)
        print(f"Amount: {self.amount:.2f}")
        print("Date:", self.date)
        print("Description:", self.description)

    '''Or this'''
    # def __str__(self):
    #     return (f"Transaction ID: {self.transaction_id}\n"
    #             f"Type: {self.transaction_type}\n"
    #             f"Amount: ${self.amount:.2f}\n"
    #             f"Date: {self.date}\n"
    #             f"Description: {self.description}")