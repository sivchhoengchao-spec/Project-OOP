class Customer:
    
    def __init__(self, customer_id, name, phone, address):
        self.customer_id = customer_id
        self.name = name
        self.phone = phone
        self.address = address

    def update_information(self, name=None, phone=None, address=None):

        if name is not None:
            self.name = name
        if phone is not None:
            self.phone = phone
        if address is not None:
            self.address = address

    def display_information(self):
        return (f"Customer ID: {self.customer_id}\n"
                f"Name: {self.name}\n"
                f"Phone: {self.phone}\n"
                f"Address: {self.address}")