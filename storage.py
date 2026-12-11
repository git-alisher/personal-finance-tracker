import json

def load_expenses():
    try:
        with open("finance.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []

def save_expenses(expenses):
    with open("finance.json", "w") as file:
        json.dump(expenses, file, indent=4)
