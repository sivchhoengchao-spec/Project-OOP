class Transaction:

    def __init__(self, transaction_id, account_number,
                 transaction_type, amount, date, description=""):

        self.transaction_id = transaction_id
        self.account_number = account_number
        self.transaction_type = transaction_type
        self.amount = amount
        self.date = date
        self.description = description

    def display(self):
        print("Transaction ID:", self.transaction_id)
        print("Account Number:", self.account_number)
        print("Transaction Type:", self.transaction_type)
        print(f"Amount: {self.amount:.2f}")
        print("Date:", self.date)
        print("Description:", self.description)