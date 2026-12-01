class Client:
    def __init__(self, account_number: str, name: str):
        self.account_number = account_number
        self.name = name
        self.balance = 0.0

    def view_balance(self):
        # print the current balance of the client
        print(f"Account Number: {self.account_number}, Name: {self.name}, Balance: ${self.balance:.2f}")