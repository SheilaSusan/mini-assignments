class Withdraw:
    """Handles withdrawal transactions for Dangote's Bank."""

    def withdraw_money(self, bank, account_number: str, amount: float):
        client = bank.get_client(account_number)
        if not client:
            print("Account not found.")
            return

        if amount <= 0:
            print("Withdrawal amount must be greater than zero.")
            return

        if amount > client.balance:
            print("Insufficient funds.")
            return

        client.balance -= amount
        print(f"Money withdrawn successfully. New balance: ${client.balance:,.2f}")