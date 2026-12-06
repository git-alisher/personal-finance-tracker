print("=== Personal Finance Tracker ===")

salary = int(input("Enter your salary: "))
food = int(input("Enter your food expenses: "))
transport = int(input("Enter your transport expenses: "))
expenses = int(input("Enter your other expnses: "))

general_expenses = food + transport + expenses
balance = salary - general_expenses
if salary > 0:
    procent_saving = balance / salary * 100
    print(f"My procent savings is {procent_saving:.2f} %")
else:
    print("We can not calculate procent saving")

if balance > 0:
    print("Good job! U save money")
elif balance == 0:
    print("Your budget is balanced")
else:
    print("You spent too much")

print(f"My general expenses is {general_expenses} KZT")
print(f"My balance is {balance} KZT")
