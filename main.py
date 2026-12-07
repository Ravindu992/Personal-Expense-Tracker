
from expense import add_income, add_expense


def display_menu():
    print("\n================================")
    print("   PERSONAL EXPENSE TRACKER")
    print("================================")
    print("1. Add Income")
    print("2. Add Expense")
    print("3. View Transactions")
    print("4. Monthly Report")
    print("5. Export Report")
    print("6. Exit")
    print("================================")


def main():
    while True:
        display_menu()

        choice = input("Enter your choice (1-6): ").strip()

        print("You selected:", choice)

        if choice == "1":
            add_income()

        elif choice == "2":
            add_expense()

        elif choice == "3":
            print("View Transactions - Coming Soon!")

        elif choice == "4":
            print("Monthly Report - Coming Soon!")

        elif choice == "5":
            print("Export Report - Coming Soon!")

        elif choice == "6":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
