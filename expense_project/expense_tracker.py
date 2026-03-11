import csv
import os
from datetime import datetime

FILE_NAME = "expenses.csv"


def initialize_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Name", "Amount"])


def add_expense():
    date = datetime.today().strftime('%Y-%m-%d')
    category = input("Enter category (Food/Travel/Shopping/etc): ")
    name = input("Enter expense name: ")
    amount = input("Enter amount: ")

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, name, amount])

    print("Expense added successfully!")


def view_expenses():
    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        next(reader)

        print("\nDate | Category | Name | Amount")
        print("-----------------------------------")

        for row in reader:
            print(row[0], "|", row[1], "|", row[2], "|", row[3])


def total_expense():
    total = 0

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        next(reader)

        for row in reader:
            total += float(row[3])

    print("Total Expense:", total)


def category_report():
    category_totals = {}

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        next(reader)

        for row in reader:
            category = row[1]
            amount = float(row[3])

            if category in category_totals:
                category_totals[category] += amount
            else:
                category_totals[category] = amount

    print("\nExpense by Category:")

    for category, total in category_totals.items():
        print(category, ":", total)


def delete_expense():
    expenses = []

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        header = next(reader)

        for row in reader:
            expenses.append(row)

    for i, expense in enumerate(expenses):
        print(i + 1, expense)

    index = int(input("Enter expense number to delete: ")) - 1

    if 0 <= index < len(expenses):
        expenses.pop(index)

    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(header)
        writer.writerows(expenses)

    print("Expense deleted.")


def menu():
    initialize_file()

    while True:
        print("\n===== Personal Expense Manager =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total Expense")
        print("4. Category Report")
        print("5. Delete Expense")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            total_expense()

        elif choice == "4":
            category_report()

        elif choice == "5":
            delete_expense()

        elif choice == "6":
            break

        else:
            print("Invalid choice")


menu()