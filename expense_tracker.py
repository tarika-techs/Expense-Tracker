import csv
from datetime import datetime
from collections import defaultdict
FILE="expenses.csv"
FIELDS=["date","category","description","amount"]
def save_expense(expense):
    try:
        with open(FILE,"r",newline="",encoding="utf-8"):
            pass
    except FileNotFoundError:
        with open(FILE,"w",newline="",encoding="utf-8") as f:
             writer = csv.DictWriter(f, fieldnames=FIELDS)
             writer.writeheader()

    with open(FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writerow(expense) 

def load_expense():
    try:
        with open(FILE,"r",newline="",encoding="utf-8") as f:
            reader=csv.DictReader(f)
            return list(reader)
    except FileNotFoundError:
        return()

def add_expense():
    print("\n--- Add New Expense ---")

    date = input("Enter date (YYYY-MM-DD): ")
    category = input("Enter category: ")
    description = input("Enter description: ")

    try:
        datetime.strptime(date, "%Y-%m-%d")
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be positive.")
            return

        expense = {
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }

        save_expense(expense)
        print("Expense added successfully!")

    except ValueError:
        print("Invalid date or amount. Please try again.")

def view_expenses():
    expenses = load_expense()

    if not expenses:
        print("No expenses found.")
        return

    print("\n--- All Expenses ---")

    for expense in expenses:
        print(
            f"Date: {expense['date']} | "
            f"Category: {expense['category']} | "
            f"Description: {expense['description']} | "
            f"Amount: {expense['amount']}"
        )

def filter_expenses():
    expenses = load_expenses()
    category = input("Enter category to filter: ").strip().lower()

    found = False

    for expense in expenses:
        if expense["category"].lower() == category:
            print(expense)
            found = True

    if not found:
        print("No expenses found in this category.")

def category_summary():
    expenses = load_expenses()
    summary = defaultdict(float)

    for expense in expenses:
        category = expense["category"]
        amount = float(expense["amount"])
        summary[category] += amount

    print("\n--- Category Summary ---")

    if not summary:
        print("No expenses available.")
        return

    for category, total in summary.items():
        print(f"{category}: ₹{total:.2f}")

def main():
    while True:
        print("\n===== PERSONAL EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter Expenses")
        print("4. Category-wise Summary")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            filter_expenses()
        elif choice == "4":
            category_summary()
        elif choice == "5":
            print("Thank you for using Expense Tracker!")
            break
        else:
            print("Invalid choice. Please try again.") 

if __name__=="__main__":
    main()        
