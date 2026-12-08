with open("expenses.txt", "r") as file:
    expenses = file.readlines()

print(type(expenses))

for i in expenses:
    print(i.strip())
