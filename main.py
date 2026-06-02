from models import Expense
from tracker import ExpenseTracker


def main():
    tracker = ExpenseTracker()

    while True:
        print("\nExpense Tracker Menu:")
        print("1. Add Expense")
        print("2. Remove Expense")
        print("3. View Expenses")
        
        print("4. Total Expenses")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            date = input("Enter date (YYYY-MM-DD): ")
            description = input("Enter description: ")
            amount = input("Enter amount: ")

            expense = Expense(date, description, amount)
            tracker.add_expense(expense)

        elif choice == "2":
            expense_id = int(input("Enter expense ID to remove: "))
            tracker.remove_expense(expense_id)

        elif choice == "3":
            tracker.view_expenses()

        elif choice == "4":
            tracker.total_expenses()

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()