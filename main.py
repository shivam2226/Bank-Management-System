from accounts import Account, InterestAccount, SavingsAccount

# --- Menu System ---
def menu():
    print("\nWelcome to the Banking System")
    print("1. Add Account")
    print("2. Show Balance")
    print("3. Deposit Money")
    print("4. Withdraw Money")
    print("5. Transfer Money")
    print("6. Exit")


accounts = {}  # dictionary to store accounts

while True:
    menu()
    choice = input("Enter your choice (1-6): ")

    if choice == "1":
        name = input("Enter account holder name: ")
        amt = float(input("Enter initial amount: "))
        acc_type = input("Choose account type: 1. Savings 2. Regular\nEnter 1 or 2: ")
        if acc_type == "1":
            accounts[name] = SavingsAccount(amt, name)
        else:
            accounts[name] = InterestAccount(amt, name)
    elif choice in ["2", "3", "4", "5"]:
        if not accounts:
            print("No accounts available. Please add an account first.")
            continue
        acc_name = input("Enter account holder name: ")
        if acc_name not in accounts:
            print("Account not found!")
            continue
        acc = accounts[acc_name]

        if choice == "2":
            acc.showBalance()
        elif choice == "3":
            amt = float(input("Enter amount to deposit: "))
            acc.deposit(amt)
        elif choice == "4":
            amt = float(input("Enter amount to withdraw: "))
            acc.withdraw(amt)
        elif choice == "5":
            amt = float(input("Enter amount to transfer: "))
            to_name = input("Enter recipient account name: ")
            if to_name not in accounts or to_name == acc_name:
                print("Invalid recipient account!")
            else:
                acc.transfer(amt, accounts[to_name])
    elif choice == "6":
        print("Thank you for using the banking system. Goodbye!")
        break
    else:
        print("Invalid choice! Please try again.\n")

