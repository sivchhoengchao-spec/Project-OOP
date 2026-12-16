from core.bank import Bank
import json
import os

class Data_manager:

    def __init__(self, bank , transaction_manager):
        
        self.bank = bank
        self.transaction_manager = transaction_manager
    
    def DataManager_load_data(self):

        "load the data from the JSON file"
        try:

            with open("accounts.json", "r") as file:
                data = json.load(file)
            
            return data

        except FileNotFoundError:
            print("File not found.")
            return []

    def DataManager_save_data(self):

        "save the data to the JSON file"
        if os.path.exists("accounts.json"):
            with open("accounts.json", "w") as file:
                json.dump(self.accounts, file, indent=4)