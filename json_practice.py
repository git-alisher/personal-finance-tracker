import json

with open("expenses.json", "r") as file:
    expenses = json.load(file)
print(type(expenses))
total = 0
for expense in expenses:
    total += expense["amount"]
    print(f"{expense['name']}: {expense['amount']}")


print(f"Total expense: {total}")