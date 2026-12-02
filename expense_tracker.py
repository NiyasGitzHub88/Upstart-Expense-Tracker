"""
Upstart Interns - Task 02: Expense Tracker

Features:
- Records expenses as dictionaries
- Validates date, category, and amount
- Saves records to a CSV file
- Calculates total spending by category
"""

import csv
from datetime import datetime
from pathlib import Path

CSV_FILE = Path("expenses.csv")
FIELDNAMES = ["date", "category", "amount"]


def validate_date(date_text):
    """Return True only when the date is in YYYY-MM-DD format and is valid."""
    try:
        datetime.strptime(date_text, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def validate_amount(amount_text):
    """Convert a valid positive amount to float; otherwise return None."""
    try:
        amount = float(amount_text)
        if amount <= 0:
            return None
        return amount
    except ValueError:
        return None


def load_expenses(filename=CSV_FILE):
    """Load existing CSV rows as a list of dictionaries."""
    expenses = []
    if filename.exists():
        with filename.open("r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                try:
                    expenses.append({
                        "date": row["date"],
                        "category": row["category"],
                        "amount": float(row["amount"])
                    })
                except (KeyError, ValueError, TypeError):
                    # Ignore malformed rows rather than stopping the program.
                    continue
    return expenses


def save_expenses(expenses, filename=CSV_FILE):
    """Write all expense dictionaries to a CSV file."""
    with filename.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writeheader()
        for expense in expenses:
            writer.writerow({
                "date": expense["date"],
                "category": expense["category"],
                "amount": f"{expense['amount']:.2f}"
            })


def add_expense(expenses):
    """Ask for expense details, validate them, and append a dictionary."""
    date_text = input("Enter date (YYYY-MM-DD): ").strip()
    if not validate_date(date_text):
        print("Invalid date. Please use a real date in YYYY-MM-DD format.")
        return

    category = input("Enter category (e.g., Food, Travel, Books): ").strip()
    if not category:
        print("Category cannot be empty.")
        return

    amount_text = input("Enter amount: ").strip()
    amount = validate_amount(amount_text)
    if amount is None:
        print("Invalid amount. Enter a number greater than zero.")
        return

    expense = {
        "date": date_text,
        "category": category.title(),
        "amount": amount
    }
    expenses.append(expense)
    save_expenses(expenses)
    print("Expense added and saved successfully.")


def show_expenses(expenses):
    """Display all saved expense records."""
    if not expenses:
        print("No expenses recorded yet.")
        return

    print("\\nDATE         CATEGORY              AMOUNT")
    print("-" * 46)
    for expense in expenses:
        print(f"{expense['date']:<12} {expense['category']:<21} {expense['amount']:>8.2f}")


def show_category_totals(expenses):
    """Calculate and display total spending for each category."""
    if not expenses:
        print("No expenses available to calculate.")
        return

    totals = {}
    for expense in expenses:
        category = expense["category"]
        totals[category] = totals.get(category, 0) + expense["amount"]

    print("\\nTOTAL SPENDING BY CATEGORY")
    print("-" * 32)
    for category, total in sorted(totals.items()):
        print(f"{category:<20} {total:>10.2f}")
    print("-" * 32)
    print(f"{'Overall total':<20} {sum(totals.values()):>10.2f}")


def main():
    expenses = load_expenses()

    while True:
        print("\\n========== EXPENSE TRACKER ==========")
        print("1. Add expense")
        print("2. View all expenses")
        print("3. Show totals by category")
        print("4. Save and exit")

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_category_totals(expenses)
        elif choice == "4":
            save_expenses(expenses)
            print(f"Expenses saved to {CSV_FILE.resolve()}")
            print("Thank you for using Expense Tracker!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
