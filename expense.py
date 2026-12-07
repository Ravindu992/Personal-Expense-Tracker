
from datetime import datetime

# Store all transactions
transactions = []


def add_income():
    print("\n--- ADD INCOME ---")

    try:
        amount = float(input("Enter income amount: "))

        if amount <= 0:
            print("Amount must be greater than zero!")
            return

        category = input("Enter income category: ")
        description = input("Enter description: ")

        transaction = {
            "type": "Income",
            "amount": amount,
            "category": category,
            "description": description,
            "date": datetime.now().strftime("%Y-%m-%d")
        }

        transactions.append(transaction)

        print("Income added successfully!")

    except ValueError:
        print("Please enter a valid amount!")


def add_expense():
    print("\n--- ADD EXPENSE ---")

    try:
        amount = float(input("Enter expense amount: "))

        if amount <= 0:
            print("Amount must be greater than zero!")
            return

        category = input("Enter expense category: ")
        description = input("Enter description: ")

        transaction = {
            "type": "Expense",
            "amount": amount,
            "category": category,
            "description": description,
            "date": datetime.now().strftime("%Y-%m-%d")
        }

        transactions.append(transaction)

        print("Expense added successfully!")

    except ValueError:
        print("Please enter a valid amount!")
