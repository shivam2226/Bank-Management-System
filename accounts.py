class Account:
    def __init__(self , initialAmt , holder_name):
        self.balance = initialAmt
        self.name = holder_name
        print(f"Account created for {self.name}\nCurrent Balance : {self.balance:.2f}\n")

    def showBalance(self):
        print(f"The current balance of {self.name} is {self.balance:.2f}\n")

    def deposit(self , amount):
        self.balance += amount
        print("Deposit successful")
        self.showBalance()

    def withdraw(self , amount):
        if self.balance >= amount:
            self.balance -= amount
            print("Withdrawal successful")
            self.showBalance()
        else:
            print("Insufficient Balance\n")

    def transfer(self , amount , account):
        if self.balance >= amount:
            print("Transferring money...💸")
            self.withdraw(amount)
            account.deposit(amount)
            print("Transfer completed...💸✅\n")
        else:
            print("Transferring money...💸\n")
            print("Transfer canceled....💸❌\nYou don't have sufficient balance\n")


class InterestAccount(Account):
    def deposit(self , amount):
        self.balance += (amount * 1.05)
        print("Deposit successful with 5% interest")
        self.showBalance()


class SavingsAccount(InterestAccount):
    def __init__(self , initialAmt , holder_name):
        super().__init__(initialAmt , holder_name)
        self.fee = 5

    def withdraw(self , amount):
        if self.balance >= amount + self.fee:
            self.balance -= (amount + self.fee)
            print(f"Withdrawal successful (Fee of {self.fee} applied)")
            self.showBalance()
        else:
            print("Insufficient Balance\n")