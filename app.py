import json

FILE = "expenses.json"

def load_expenses():
    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except:
        return []

def save_expenses(expenses):
    with open(FILE, "w") as f:
        json.dump(expenses, f)

def add_expense(expenses):
    name = input("Enter expense name: ")
    amount = float(input("Enter amount: "))
    expenses.append({"name": name, "amount": amount})
    save_expenses(expenses)
    print("Expense added!")

def view_expenses(expenses):
    total = 0
    for e in expenses:
        print(f"{e['name']} - ₹{e['amount']}")
        total += e['amount']
    print("Total spent:", total)

def main():
    expenses = load_expenses()

    while True:
        print("\n1. Add Expense")
        print("2. View Expenses")
        print("3. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            break
        else:
            print("Invalid option")

main()