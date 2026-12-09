class BankAccount:
    def __init__(self, account_holder, account_number, balance):
        self.account_holder = account_holder
        self.account_number = account_number
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Invalid amount")
        else:
            self.balance += amount
            print("Deposit successful")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid amount")
        elif amount > self.balance:
            print("Insufficient balance")
        else:
            self.balance -= amount
            print("Withdrawal successful")

    def display_balance(self):
        print("Current balance:", self.balance)


account_holder = input("Enter account holder name: ")
account_number = int(input("Enter account number: "))
balance = int(input("Enter current balance: "))

b1 = BankAccount(account_holder, account_number, balance)

print("\n1.Deposit\n2.Withdraw\n3.Check Balance")
choice = int(input("Enter your choice: "))

if choice == 1:
    amount = int(input("Enter amount: "))
    b1.deposit(amount)
    b1.display_balance()

elif choice == 2:
    amount = int(input("Enter amount: "))
    b1.withdraw(amount)
    b1.display_balance()

elif choice == 3:
    b1.display_balance()

else:
    print("Invalid choice")