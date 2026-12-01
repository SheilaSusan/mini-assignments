from bank import Bank
from deposit import Deposit
from withdraw import Withdraw
from transfer import Transfer


def main():
    # Create objects from each separate file's class
    dangote_bank = Bank("Dangote's Bank")
    deposit_service = Deposit()
    withdraw_service = Withdraw()
    transfer_service = Transfer()

    while True:
        print("\n====================================")
        print("      WELCOME TO DANGOTE'S BANK     ")
        print("====================================")
        print("1. Open a bank account")
        print("2. Deposit money")
        print("3. Withdraw money")
        print("4. View bank balance")
        print("5. Transfer money")
        print("6. Exit")

        choice = input("\nEnter your choice (1-6): ").strip()

        if choice == "1":
            acc_num = input("Enter new account number: ").strip()
            name = input("Enter client name: ").strip()
            dangote_bank.open_account(acc_num, name)

        elif choice == "2":
            acc_num = input("Enter account number: ").strip()
            try:
                amount = float(input("Enter amount to deposit ($): "))
                deposit_service.deposit_money(dangote_bank, acc_num, amount)
            except ValueError:
                print("Invalid amount. Please enter a number.")

        elif choice == "3":
            acc_num = input("Enter account number: ").strip()
            try:
                amount = float(input("Enter amount to withdraw ($): "))
                withdraw_service.withdraw_money(dangote_bank, acc_num, amount)
            except ValueError:
                print("Invalid amount. Please enter a number.")

        elif choice == "4":
            acc_num = input("Enter account number: ").strip()
            client = dangote_bank.get_client(acc_num)
            if client:
                client.view_balance()
            else:
                print("Account not found.")

        elif choice == "5":
            sender_acc = input("Enter sender account number: ").strip()
            receiver_acc = input("Enter receiver account number: ").strip()
            try:
                amount = float(input("Enter amount to transfer ($): "))
                transfer_service.transfer_money(
                    dangote_bank, sender_acc, receiver_acc, amount
                )
            except ValueError:
                print("Invalid amount. Please enter a number.")

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please select 1-6.")


if __name__ == "__main__":
    main()