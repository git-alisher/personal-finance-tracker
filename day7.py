class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = 0
        self.balance = balance
    def show_balance(self):
        print(self.__balance)
    @property
    def balance(self):
        return self.__balance
    @balance.setter
    def balance(self, amount):
        if amount >= 0:
            self.__balance = amount
        else:
            print("Your balance error")
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
        else:
            print("Invalid number, amount must be over 0")
    def withdraw(self, amount):
        if amount > 0 and self.__balance >= amount:
            self.__balance -= amount
        else:
            print("Error, try again please!")
class SavingsAccount(BankAccount):
    def __init__(self, owner, balance, interest_rate):
        super().__init__(owner, balance)
        self.interest_rate = interest_rate
    def add_interest(self):
        interest = self.balance * self.interest_rate / 100
        self.deposit(interest)
class PremiumAccount(BankAccount):
    def withdraw(self, amount):
        comission = amount * 1 / 100
        total = amount + comission
        super().withdraw(total)


def main():
    account = BankAccount("Alisher", 10000)
    accountrate = SavingsAccount("Alisher", 20000, 5)
    accountprem = PremiumAccount("Alisher", 30000)
    account.deposit(5000)
    accountrate.add_interest()
    accountprem.withdraw(5000)
    
    print(account.owner, account.balance)
    print(accountrate.owner, accountrate.balance)
    print(accountprem.owner, accountprem.balance)

if __name__ == "__main__":
    main()
