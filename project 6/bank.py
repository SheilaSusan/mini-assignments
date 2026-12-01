from client import Client

class Bank:
    def __init__(self, bank_name: str = "Dangote's Bank"):
        self.bank_name = bank_name
        self.clients: dict[str, Client] = {}

    def open_account(self, account_number: str, name: str):
        if account_number in self.clients:
            print(f"Account with number {account_number} already exists.")
        else:
            new_client = Client(account_number, name)
            self.clients[account_number] = new_client
            print(f"Account for {name} opened successfully.") 

    def get_client(self, account_number: str):
        """Helper method to find and return a client by account number."""
        return self.clients.get(account_number)  

        