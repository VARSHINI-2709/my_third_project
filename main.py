expenses = []
def add_expense():
    name = input("Enter expense name:")
    amount = float(input("Enter amount:"))
    category = input("Enter category(Food/Travel/Shopping/Other):")
    expense = {
        "name": name,
        "amount": amount,
        "category": category
    }
    expenses.append(expense)
    print("Expense added successfully!\n")
def view_expenses():
    if len(expenses) == 0:
        print("No expenses recorded.\n")
    else:
        print("\n Expense Details")
        for expense in expenses:
            print("Name:", expense["name"])
            print("Amount:Rs.", expense["amount"])
            print("Category:", expense["category"])
def total_expenses():
    total = 0
    for expense in expenses:
        total += expense["amount"]
    print("Total Expenses: Rs.", total)
def category_expenses():
    category = input("Enter category: ")
    total = 0
    for expense in expenses:
        if expense["category"].lower() == category.lower():
            total += expense["amount"]
    print("Total spending in", category,": Rs.",total)
while True:
    print("/n EXPENSE TRACKER")
    print("1. Add Expense")
    print("2. View Expense")
    print("3.Total Expense")
    print("4. Category-wise Expense")
    print("5. Exit")
    choice = input("Enter your choice:")
    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        total_expenses()
    elif choice == "4":
        category_expenses()
    elif choice == "5":
        print("Thank you for using Expense Tracker!")
        break
    else:
        print("Invalid choice.Try again.")


