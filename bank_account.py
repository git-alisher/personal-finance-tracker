class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance
    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Succesfull deposit")
        else:
            print("Please try again with positive deposit")
    def withdraw(self, amount):
        if amount > 0 and self.balance >= amount:
            self.balance -= amount
            print("Succesfull withdraw")
        elif amount <= 0:
            print("Invalid number")
        else:
            print("Insufficient funds")
    def show_balance(self):
        print(f"{self.owner}'s balance: {self.balance} KZT")

def main():
    account = BankAccount("Alisher", 10000)
    account.withdraw(10000)
    account.show_balance()

if __name__ == "__main__":
    main()