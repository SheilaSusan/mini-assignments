class Deposit:
    """Handles deposit transactions for Dangote's Bank."""

    def deposit_money(self, bank, account_number: str, amount: float):
        client = bank.get_client(account_number)
        if not client:
            print("Account not found.")
            return

        if amount <= 0:
            print("Deposit amount must be greater than zero.")
            return

        client.balance += amount
        print(f"Money deposited successfully. New balance: ${client.balance:,.2f}")