import json
print("=== Personal Finance Tracker ===")

def load_expenses():
    try:
        with open("finance.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []

def save_expenses(expenses):
    with open("finance.json", "w") as file:
        json.dump(expenses, file, indent=4)     
    
salary = int(input("Enter your salary: "))
expenses = load_expenses()
general_expenses = sum(expenses)

while True:
    expense = int(input("Enter expenses: "))

    if expense == 0:
        break
    expenses.append(expense)
    save_expenses(expenses)
    general_expenses += expense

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
