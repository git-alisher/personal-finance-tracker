expenses = [
    {"name": "Food", "amount": 3000},
    {"name": "Taxi", "amount": 1500},
    {"name": "Coffee", "amount": 1000}
]

def calculate_total(expenses):
    total = 0
    for expense in expenses:
        total += expense["amount"]
    return total
total_expenses = calculate_total(expenses)
print(f"Total expenses: {total_expenses}")
