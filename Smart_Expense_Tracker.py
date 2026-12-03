print("====================================")
print("       SMART EXPENSE TRACKER")
print("====================================")

expenses = []

while True:

    print("\n----------- MAIN MENU -----------")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Calculate Total Expenses")
    print("4. View Category-wise Expenses")
    print("5. Exit")
    print("---------------------------------")

    choice = int(input("Enter your choice (1-5): "))

    if choice == 1:

        date = input("Enter date: ")
        name = input("Enter expense name: ")

        print("\nSelect Category:")
        print("1. Food")
        print("2. Travel")
        print("3. Shopping")
        print("4. Bills")
        print("5. Other")

        category_choice = int(input("Enter category choice: "))

        if category_choice == 1:
            category = "Food"
        elif category_choice == 2:
            category = "Travel"
        elif category_choice == 3:
            category = "Shopping"
        elif category_choice == 4:
            category = "Bills"
        elif category_choice == 5:
            category = "Other"
        else:
            print("Invalid Category!")
            continue

        amount = float(input("Enter expense amount: "))

        expenses.append([date, name, category, amount])

        print("Expense added successfully!")

    elif choice == 2:

        print("\n--------- EXPENSE RECORDS ---------")

        if len(expenses) == 0:
            print("No expenses recorded.")

        else:
            for expense in expenses:
                print("Date:", expense[0])
                print("Name:", expense[1])
                print("Category:", expense[2])
                print("Amount: Rs.", expense[3])
                print("---------------------------------")

    elif choice == 3:

        total = 0

        for expense in expenses:
            total = total + expense[3]

        print("\nTotal Expenses = Rs.", total)

    elif choice == 4:

        print("\n------ CATEGORY-WISE EXPENSES ------")

        categories = ["Food", "Travel", "Shopping",
                      "Bills", "Other"]

        for category in categories:

            category_total = 0

            for expense in expenses:

                if expense[2] == category:
                    category_total = category_total + expense[3]

            print(category, "= Rs.", category_total)

    elif choice == 5:

        print("\nThank you for using Smart Expense Tracker!")
        print("Have a nice day!")
        break

    else:
        print("Invalid Choice! Please enter 1-5.")
