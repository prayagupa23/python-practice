class BankAccount:
    def __init__(self,account_holder,balance):
        self.account_holder = account_holder
        self.balance = balance

class SavingsAccount(BankAccount):
    def calculate_interest(self,rate):
        return self.balance * rate / 100

class CurrentAccount(BankAccount):
    def overdraft_limit(self,limit):
        return self.balance + limit

s1 = SavingsAccount("Prayag",50000)
c1 = CurrentAccount("Samir",10000)

print("Interest:",s1.calculate_interest(5))
print("Maximum Withdrawal:",c1.overdraft_limit(5000))