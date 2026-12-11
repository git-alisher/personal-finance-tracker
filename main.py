from storage import save_expenses, load_expenses
from menu import show_menu

def main():
    salary = int(input("Enter your salary: "))
    expenses = load_expenses()
    general_expenses = sum(expenses)

    while True:
        show_menu()
        menu = input("Choose an option: ")
        if menu == "5":
            break
        elif menu == "1":
            try:
                add_expense = int(input("Enter expense: "))
                if add_expense <= 0:
                    print("Expense must be greater than zero.")
                else:
                    expenses.append(add_expense)
                    save_expenses(expenses)
                    print("Expense added successfully!")
            except ValueError:
                print("Invalid number. Enter a number.")
        elif menu == "2":
            print("=== Your expenses ===")
            for expense in expenses:
                print(expense)
        elif menu == "3":
            print(f"Total expenses: {sum(expenses)} KZT")
        elif menu == "4":
            balance = salary - sum(expenses)
            print(f"Your balance: {balance} KZT")
        else:
            print("Invalid option. Please try again.") 

if __name__ == "__main__":
    main()

# #while True:
#     expense = int(input("Enter expenses: "))

#     if expense == 0:
#         break
#     expenses.append(expense)
#     save_expenses(expenses)
#     general_expenses += expense

# balance = salary - general_expenses
# if salary > 0:
#     procent_saving = balance / salary * 100
#     print(f"My procent savings is {procent_saving:.2f} %")
# else:
#     print("We can not calculate procent saving")

# if balance > 0:
#     print("Good job! U save money")
# elif balance == 0:
#     print("Your budget is balanced")
# else:
#     print("You spent too much")

# print(f"My general expenses is {general_expenses} KZT")
# print(f"My balance is {balance} KZT")
