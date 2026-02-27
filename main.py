from manager import ExpenseManager
from expense import Expense

def main():
    manager = ExpenseManager()

    while True:
        print("\nExpense Tracker")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. View Total")
        print("4. Delete Expense")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            title = input("Enter title: ")
            amount = input("Enter amount: ")
            category = input("Enter category: ")

            expense = Expense(title, amount, category)
            manager.add_expense(expense)

            print("Expense added successfully!")

        elif choice == "2":
            expenses = manager.get_all_expenses()

            if not expenses:
                print("No expenses found.")
            else:
                for i, exp in enumerate(expenses):
                    print(f"{i}: {exp}")

        elif choice == "3":
            print("Total Spending:", manager.get_total())

        elif choice == "4":
            expenses = manager.get_all_expenses()

            if not expenses:
                print("No expenses to delete.")
            else:
                for i, exp in enumerate(expenses):
                    print(f"{i}: {exp}")

                try:
                    index = int(input("Enter index to delete: "))
                    if manager.delete_expense(index):
                        print("Deleted successfully!")
                    else:
                        print("Invalid index!")
                except ValueError:
                    print("Please enter a valid number!")

        elif choice == "5":
            print("Goodbye 👋")
            break

        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()