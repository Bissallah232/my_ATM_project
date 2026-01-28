import datetime

balance = 90000
correct_pin = "1333"
transaction_history = []

print("=" * 40)
print("WELCOME TO ATM")
print("=" * 40)

attempts = 3

while attempts > 0:
    pin = input("Enter your 4-digit pin: ")
    if pin == correct_pin:
        print("PIN verified successfully!\n")
        break
    else:
        attempts -= 1
        print(f"Incorrect PIN. Attempts left: {attempts}")

    if attempts == 0:
        print("Too many failed attempts. Card blocked.")
        exit()

while True:
    print("\n" + "=" * 40)
    print("ATM MENU")
    print("=" * 40)
    print("1. Withdraw money")
    print("2. Deposit money")
    print("3. Check balance")
    print("4. View transaction history")
    print("5. Exit")

    choice = input("Choose an option (1-5): ")

    if choice == "1":
        try:
            amount = int(input("Enter amount to withdraw: $"))
            if amount <= 0:
                print("Amount must be greater than zero!")
            elif amount <= balance:
                balance -= amount
                time = datetime.datetime.now()
                transaction_history.append(f"{time} - Withdrawal: ${amount}")
                print(f"Please take your cash.")
                print(f"Remaining balance: ${balance}")
            else:
                print("Insufficient balance!")
        except ValueError:
            print("Invalid input! Please enter a valid amount.")

    elif choice == "2":
        try:
            amount = int(input("Enter amount to deposit: $"))
            if amount <= 0:
                print("Amount must be greater than zero!")
            else:
                balance += amount
                time = datetime.datetime.now()
                transaction_history.append(f"{time} - Deposit: ${amount}")
                print(f"Deposit successful!")
                print(f"Current balance: ${balance}")
        except ValueError:
            print("Invalid input! Please enter a valid amount.")

    elif choice == "3":
        print(f"\nYour current balance: ${balance}")

    elif choice == "4":
        if transaction_history:
            print("\nTransaction History:")
            print("-" * 40)
            for transaction in transaction_history:
                print(transaction)
            print("-" * 40)
        else:
            print("No transactions yet.")

    elif choice == "5":
        print("Thank you for using ATM. Goodbye!")
        break

    else:
        print("Invalid choice! Please select a valid option.")