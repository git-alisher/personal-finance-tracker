expenses = []

for i in range(3):
    name= input("Enter your name: ")
    amount= int(input("Enter your amount: "))

    expense = {
        "name": name,
        "amount": amount
    }

    expenses.append(expense)

total = 0

for expense in expenses:
    total += expense["amount"]
    print(f"{expense['name']}, {expense['amount']}")
print(total)
