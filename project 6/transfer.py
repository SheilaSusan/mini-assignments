class Transfer:
    """Handles money transfers between two clients at Dangote's Bank."""

    def transfer_money(self, bank, sender_acc: str, receiver_acc: str, amount: float):
        sender = bank.get_client(sender_acc)
        receiver = bank.get_client(receiver_acc)

        if not sender or not receiver:
            print("One or both accounts not found.")
            return

        if amount <= 0:
            print("Transfer amount must be greater than zero.")
            return

        if amount > sender.balance:
            print("Insufficient funds for transfer.")
            return

        sender.balance -= amount
        receiver.balance += amount
        print(
            f"Successfully transferred ${amount:,.2f} from {sender.name} "
            f"to {receiver.name}."
        )