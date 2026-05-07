import json
import os
from datetime import datetime
from collections import defaultdict

# ==============================
# CONFIG
# ==============================
DATA_FILE = "expenses.json"

# ==============================
# MANAGER CLASS
# ==============================
class ExpenseManager:
    """
    Handles all expense operations
    """

    def __init__(self):
        self.expenses = []

    def add_expense(self, expense):
        self.expenses.append(expense)

    def get_all(self):
        return self.expenses

    def search(self, keyword):
        return [e for e in self.expenses if keyword.lower() in e.category.lower()]


# ==============================
# UI FUNCTIONS
# ==============================
def reset():
    print("\033[0m", end="")


def header():
    print("\n" + "=" * 70)
    print("               PERSONAL FINANCE TRACKER")
    print("=" * 70)
    reset()


def menu():
    print("\n" + "=" * 70)
    print("                       MAIN MENU")
    print("=" * 70)
    print("1. Add New Expense")
    print("2. View All Expenses")
    print("3. Search Expenses")
    print("4. Generate Monthly Report")
    print("5. View Category Breakdown")
    print("6. Set/Update Budget")
    print("7. Export Data to CSV")
    print("8. View Statistics")
    print("9. Backup/Restore Data")
    print("0. Exit")
    print("=" * 70)
    reset()


# ==============================
# FEATURES
# ==============================
def add_expense(manager):
    print("\n--- ADD NEW EXPENSE ---")   
    # Implementation would go here
    print("\nExpense added successfully!")

def view_expenses(manager):
    print("\n--- ALL EXPENSES ---")
    # Implementation would go here
    print("Displaying all expenses..")

def search_expenses(manager):
    print("\n--- SEARCH RESULTS ---")
    # Implementation would go here
    print("Searching expenses..") 
   
def show_monthly(manager):
    print("\n--- MONTHLY REPORT ---")
    # Implementation would go here
    print("Generating monthly report..")
    
def show_category(manager):
    print("\n--- CATEGORY BREAKDOWN ---")
    # Implementation would go here
    print("Showing category breakdown..")

def set_budget(manager):
    print("\n--- SET/UPDATE BUDGET---")
    # Implementation would go here
    print("Setting budget..")

def export_data(manager):
    print("\n--- EXPORT DATA---")
    # Implementation would go here
    print("Exporting data..")

def view_statistics(manager):
    print("\n--- STATISTICS---")
    # Implementation would go here
    print("Showing statistics..")

def backup_restore(manager):
    print("\n--- BACKUP/RESTORE---")
    # Implementation would go here
    print("Managing backups..")

# ==============================
# MAIN PROGRAM
# ==============================
def main():
    manager = ExpenseManager()
    

    header()

    while True:
        menu()
        choice = input("Enter your choice (0-9): ")

        if choice == "1":
            add_expense(manager)

        elif choice == "2":
            view_expenses(manager)

        elif choice == "3":
            search_expenses(manager)

        elif choice == "4":
            show_monthly(manager)

        elif choice == "5":
            show_category(manager)
        
        elif choice == "6":
            set_budget(manager)

        elif choice == "7":
            export_data(manager)

        elif choice == "8":
            view_statistics(manager)

        elif choice == "9":
            backup_restore(manager)

        elif choice == "0":
            print("\n" + "=" * 70)
            print("Thank you for using Personal Finance Tracker!")
            print("=" * 70)
            reset()
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()