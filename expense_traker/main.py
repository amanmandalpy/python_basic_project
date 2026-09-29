import json
import os

# main.py jis folder mein hai, us folder ka path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# expenses.json ka complete path
FILE_NAME = os.path.join(BASE_DIR, "expenses.json")

# Saare expenses yahan temporarily store honge
expenses = []


def load_expenses():
    global expenses

    try:
        with open(FILE_NAME, "r") as file:
            expenses = json.load(file)

    except FileNotFoundError:
        expenses = []

    except json.JSONDecodeError:
        print("Warning: expenses.json contains invalid JSON.")
        expenses = []


def save_expenses():
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)

    print(f"Data saved to: {FILE_NAME}")


def add_expense():
    title = input("Enter expense title: ")

    try:
        amount = float(input("Enter amount: "))
    except ValueError:
        print("Invalid amount. Please enter a number.")
        return

    category = input("Enter category: ")

    expense = {"title": title, "amount": amount, "category": category}

    expenses.append(expense)

    save_expenses()

    print("Expense added successfully!")


def view_expenses():
    if not expenses:
        print("No expenses found.")
        return

    print("\n===== ALL EXPENSES =====")

    for index, expense in enumerate(expenses, start=1):
        print(
            f"{index}. "
            f"Title: {expense['title']} | "
            f"Amount: ₹{expense['amount']} | "
            f"Category: {expense['category']}"
        )


def show_total():
    if not expenses:
        print("No expenses found.")
        return

    total = 0

    for expense in expenses:
        total += expense["amount"]

    print(f"Total Expense: ₹{total}")


def search_expense():
    if not expenses:
        print("No expenses found.")
        return

    keyword = input("Enter title or category to search: ").lower()

    found = False

    for expense in expenses:
        if (
            keyword in expense["title"].lower()
            or keyword in expense["category"].lower()
        ):
            print(
                f"Title: {expense['title']} | "
                f"Amount: ₹{expense['amount']} | "
                f"Category: {expense['category']}"
            )

            found = True

    if not found:
        print("No matching expense found.")


def delete_expense():
    if not expenses:
        print("No expenses found.")
        return

    view_expenses()

    try:
        number = int(input("Enter expense number to delete: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    if number < 1 or number > len(expenses):
        print("Invalid expense number.")
        return

    deleted_expense = expenses.pop(number - 1)

    save_expenses()

    print(f"Deleted: {deleted_expense['title']} " f"- ₹{deleted_expense['amount']}")


def main():
    # Program start hote hi saved data load hoga
    load_expenses()

    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Show Total")
        print("4. Search Expense")
        print("5. Delete Expense")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            show_total()

        elif choice == "4":
            search_expense()

        elif choice == "5":
            delete_expense()

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please select 1-6.")


main()
#############################################################
# expenses = []


# def add_expense():
#     title = input("Enter expense title: ")

#     try:
#         amount = float(input("Enter amount: "))
#     except ValueError:
#         print("Invalid amount. Please enter a number.")
#         return

#     category = input("Enter category: ")

#     expense = {"title": title, "amount": amount, "category": category}

#     expenses.append(expense)

#     print("Expense added successfully!")


# def view_expenses():
#     if not expenses:
#         print("No expenses found.")
#         return

#     print("\n===== ALL EXPENSES =====")

#     for expense in expenses:
#         print(
#             f"Title: {expense['title']} | "
#             f"Amount: ₹{expense['amount']} | "
#             f"Category: {expense['category']}"
#         )


# def show_total():
#     total = 0

#     for expense in expenses:
#         total += expense["amount"]

#     print(f"Total Expense: ₹{total}")


# def main():
#     while True:
#         print("\n===== EXPENSE TRACKER =====")
#         print("1. Add Expense")
#         print("2. View Expenses")
#         print("3. Show Total")
#         print("4. Exit")

#         choice = input("Enter your choice: ")

#         if choice == "1":
#             add_expense()

#         elif choice == "2":
#             view_expenses()

#         elif choice == "3":
#             show_total()

#         elif choice == "4":
#             print("Goodbye!")
#             break

#         else:
#             print("Invalid choice. Please select 1, 2, 3, or 4.")


# main()
