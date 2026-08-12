# ==========================================
# Program: Expense Tracker Application
# Description:
# A menu-driven Expense Tracker that stores
# expense records in a CSV file.
#
# Features:
# 1. Add new expense
# 2. View all expenses
# 3. Category-wise spending summary
# 4. Exit
# ==========================================

import csv
from datetime import datetime

FILE_NAME = "expenses.csv"


# ==========================================
# Function: Initialize CSV File
# ==========================================

def initialize_file():
    try:
        with open(FILE_NAME, "x", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Amount", "Note"])
    except FileExistsError:
        pass


# ==========================================
# Function: Add Expense
# ==========================================

def add_expense():
    try:
        # Get date
        date = input("Enter date (DD-MM-YYYY): ")

        # Validate date
        datetime.strptime(date, "%d-%m-%Y")

        # Get category
        category = input("Enter category: ").strip()

        if not category:
            raise ValueError("Category cannot be empty.")

        # Get amount
        amount = float(input("Enter amount: "))

        if amount <= 0:
            raise ValueError("Amount must be greater than 0.")

        # Get optional note
        note = input("Enter note (optional): ").strip()

        # Save expense
        with open(FILE_NAME, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([date, category, amount, note])

        print("\nExpense added successfully!")

    except ValueError as e:
        print(f"\nInvalid input: {e}")

    except Exception as e:
        print(f"\nSomething went wrong: {e}")


# ==========================================
# Function: View All Expenses
# ==========================================

def view_expenses():
    try:
        with open(FILE_NAME, "r", newline="") as file:
            reader = csv.DictReader(file)

            expenses = list(reader)

            if not expenses:
                print("\nNo expenses recorded.")
                return

            print("\n" + "=" * 75)
            print("                         ALL EXPENSES")
            print("=" * 75)

            print(f"{'Date':<15}{'Category':<20}{'Amount':<15}{'Note':<25}")
            print("-" * 75)

            total = 0

            for expense in expenses:
                amount = float(expense["Amount"])
                total += amount

                print(
                    f"{expense['Date']:<15}"
                    f"{expense['Category']:<20}"
                    f"₹{amount:<14.2f}"
                    f"{expense['Note']:<25}"
                )

            print("-" * 75)
            print(f"{'Total Amount Spent:':<35} ₹{total:.2f}")
            print("=" * 75)

    except FileNotFoundError:
        print("\nExpense file not found.")

    except Exception as e:
        print(f"\nSomething went wrong: {e}")


# ==========================================
# Function: Category-wise Summary
# ==========================================

def category_summary():
    try:
        with open(FILE_NAME, "r", newline="") as file:
            reader = csv.DictReader(file)

            summary = {}

            for expense in reader:
                category = expense["Category"]
                amount = float(expense["Amount"])

                if category in summary:
                    summary[category] += amount
                else:
                    summary[category] = amount

            if not summary:
                print("\nNo expenses recorded.")
                return

            print("\n" + "=" * 45)
            print("             CATEGORY-WISE SUMMARY")
            print("=" * 45)

            print(f"{'Category':<25}{'Total Spent':>15}")
            print("-" * 45)

            for category, amount in summary.items():
                print(f"{category:<25}₹{amount:>14.2f}")

            print("=" * 45)

    except FileNotFoundError:
        print("\nExpense file not found.")

    except Exception as e:
        print(f"\nSomething went wrong: {e}")


# ==========================================
# Function: Main Menu
# ==========================================

def main():
    initialize_file()

    while True:
        print("\n")
        print("=" * 45)
        print("          EXPENSE TRACKER APPLICATION")
        print("=" * 45)

        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Category-wise Spending Summary")
        print("4. Exit")

        print("=" * 45)

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            category_summary()

        elif choice == "4":
            print("\nThank you for using Expense Tracker!")
            break

        else:
            print("\nInvalid choice! Please enter a number between 1 and 4.")


# ==========================================
# Program Execution
# ==========================================

if __name__ == "__main__":
    main()