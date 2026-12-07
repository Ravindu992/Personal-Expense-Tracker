
import json
from datetime import datetime
from pathlib import Path


# JSON file location
DATA_FILE = Path(__file__).with_name("transactions.json")


# Load transactions from JSON file
def load_transactions():
    if not DATA_FILE.exists():
        return []

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

            if isinstance(data, list):
                return data

            print("Invalid transaction data!")
            return []

    except json.JSONDecodeError:
        print("Transaction file is empty or corrupted!")
        return []

    except OSError as error:
        print("Error loading transactions:", error)
        return []


# Save transactions to JSON file
def save_transactions():
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(transactions, file, indent=4)

        print("Data saved successfully!")

    except OSError as error:
        print("Error saving transactions:", error)


# Load existing transactions when program starts
transactions = load_transactions()


# Add Income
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
        save_transactions()

        print("Income added successfully!")

    except ValueError:
        print("Please enter a valid amount!")


# Add Expense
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
        save_transactions()

        print("Expense added successfully!")

    except ValueError:
        print("Please enter a valid amount!")
