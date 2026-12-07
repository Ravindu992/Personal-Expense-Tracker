
from expense import add_income, add_expense, view_transactions
from report import monthly_report
from export import export_report


# Display Main Menu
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


# Main Program
def main():

    while True:

        display_menu()

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":

            add_income()

        elif choice == "2":

            add_expense()

        elif choice == "3":

            view_transactions()

        elif choice == "4":

            monthly_report()

        elif choice == "5":

            export_report()

        elif choice == "6":

            print("\nThank you for using Expense Tracker!")
            print("Goodbye!")
            break

        else:

            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
