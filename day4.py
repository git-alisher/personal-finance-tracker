def problem():
    expenses = "1000,2000,3500,1500"

    expenses = expenses.split(",")

    numbers = []

    for number in expenses:
        number = int(number)
        numbers.append(number)

    print(numbers)
    print(sum(numbers))
def problem_2():
    expense = input("Enter expense: ")

    expense = expense.replace("тг", "")

    expense = expense.replace(" ", "")

    if expense.isdigit():
        expense = int(expense)
        print(expense)
    else:
        print("Invalid expense")

from calculator import add, subtract, multiply

a = 100
b = 20

print(add(a, b))
print(subtract(a, b))
print(multiply(a, b))