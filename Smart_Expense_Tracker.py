import csv
import os
from datetime import datetime

FILE = "expenses.csv"
CATEGORIES = {1: "Food", 2: "Travel", 3: "Shopping", 4: "Bills", 5: "Other"}


def get_int(prompt, low, high):
    while True:
        try:
            value = int(input(prompt))
            if low <= value <= high:
                return value
            print(f"Enter a number between {low} and {high}.")
        except ValueError:
            print("Please enter a valid number.")


def get_amount(prompt):
    while True:
        try:
            value = float(input(prompt))
            if value > 0:
                return value
            print("Amount must be greater than 0.")
        except ValueError:
            print("Please enter a valid amount.")


def get_date(prompt):
    while True:
        text = input(prompt).strip()
        if text == "":
            return datetime.now().strftime("%d-%m-%Y")
        try:
            return datetime.strptime(text, "%d-%m-%Y").strftime("%d-%m-%Y")
        except ValueError:
            print("Use DD-MM-YYYY format (or press Enter for today).")


def load_expenses():
    if not os.path.exists(FILE):
        return []
    with open(FILE, newline="") as f:
        return [
            {"date": r["date"], "name": r["name"],
             "category": r["category"], "amount": float(r["amount"])}
            for r in csv.DictReader(f)
        ]


def save_expenses(expenses):
    with open(FILE, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["date", "name", "category", "amount"])
        writer.writeheader()
        writer.writerows(expenses)


def add_expense(expenses):
    date = get_date("Enter date (DD-MM-YYYY, Enter = today): ")
    name = input("Enter expense name: ").strip() or "Unnamed"

    print("\nSelect Category:")
    for num, cat in CATEGORIES.items():
        print(f"{num}. {cat}")
    category = CATEGORIES[get_int("Enter category choice: ", 1, 5)]

    amount = get_amount("Enter expense amount: ")
    expenses.append({"date": date, "name": name,
                     "category": category, "amount": amount})
    save_expenses(expenses)
    print("Expense added successfully!")


def view_expenses(expenses):
    print("\n--------- EXPENSE RECORDS ---------")
    if not expenses:
        print("No expenses recorded.")
        return
    for e in expenses:
        print(f"Date: {e['date']}")
        print(f"Name: {e['name']}")
        print(f"Category: {e['category']}")
        print(f"Amount: Rs. {e['amount']:.2f}")
        print("-" * 33)


def show_total(expenses):
    total = sum(e["amount"] for e in expenses)
    print(f"\nTotal Expenses = Rs. {total:.2f}")


def show_by_category(expenses):
    print("\n------ CATEGORY-WISE EXPENSES ------")
    for cat in CATEGORIES.values():
        cat_total = sum(e["amount"] for e in expenses if e["category"] == cat)
        print(f"{cat:<10} = Rs. {cat_total:.2f}")


def main():
    print("=" * 36)
    print("       SMART EXPENSE TRACKER")
    print("=" * 36)

    expenses = load_expenses()

    while True:
        print("\n----------- MAIN MENU -----------")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Calculate Total Expenses")
        print("4. View Category-wise Expenses")
        print("5. Exit")
        print("-" * 33)

        choice = get_int("Enter your choice (1-5): ", 1, 5)

        if choice == 1:
            add_expense(expenses)
        elif choice == 2:
            view_expenses(expenses)
        elif choice == 3:
            show_total(expenses)
        elif choice == 4:
            show_by_category(expenses)
        else:
            print("\nThank you for using Smart Expense Tracker!")
            break


if __name__ == "__main__":
    main()
