class BankAccount:
    def __init__(self, name, balance=0):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Deposited:", amount)
        else:
            print("Invalid amount")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient balance")
        elif amount <= 0:
            print("Invalid amount")
        else:
            self.balance -= amount
            print("Withdrawn:", amount)

    def check_balance(self):
        print("Current balance:", self.balance)


# 🔹 Main Program
name = input("Enter your name: ")
account = BankAccount(name, 1000)   # starting balance

while True:
    print("\n1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Exit")

    try:
        choice = int(input("Enter choice: "))

        if choice == 1:
            amt = float(input("Enter amount: "))
            account.deposit(amt)

        elif choice == 2:
            amt = float(input("Enter amount: "))
            account.withdraw(amt)

        elif choice == 3:
            account.check_balance()

        elif choice == 4:
            print("Thank you!")
            break

        else:
            print("Invalid choice")

    except ValueError:
        print("Please enter valid input")