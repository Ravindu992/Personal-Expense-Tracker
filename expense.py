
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


# Load existing transactions
transactions = load_transactions()


# Add Income
def add_income():

    print("\n--- ADD INCOME ---")

    try:
        amount = float(input("Enter income amount: "))

        if amount <= 0:
            print("Amount must be greater than zero!")
            return

        category = input("Enter income category: ").strip()
        description = input("Enter description: ").strip()

        if not category or not description:
            print("Category and description cannot be empty!")
            return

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

        category = input("Enter expense category: ").strip()
        description = input("Enter description: ").strip()

        if not category or not description:
            print("Category and description cannot be empty!")
            return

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


# View All Transactions
def view_transactions():

    print("\n========== ALL TRANSACTIONS ==========")

    if not transactions:
        print("No transactions found!")
        return

    total_income = 0
    total_expense = 0

    print("-" * 105)

    print(
        f"{'No.':<5}"
        f"{'Date':<13}"
        f"{'Type':<12}"
        f"{'Category':<18}"
        f"{'Description':<32}"
        f"{'Amount':>15}"
    )

    print("-" * 105)

    for index, transaction in enumerate(transactions, start=1):

        transaction_type = transaction["type"]
        amount = float(transaction["amount"])

        if transaction_type == "Income":
            total_income += amount

        elif transaction_type == "Expense":
            total_expense += amount

        print(
            f"{index:<5}"
            f"{transaction['date']:<13}"
            f"{transaction_type:<12}"
            f"{transaction['category'][:16]:<18}"
            f"{transaction['description'][:30]:<32}"
            f"{amount:>15,.2f}"
        )

    print("-" * 105)

    balance = total_income - total_expense

    print("\n========== FINANCIAL SUMMARY ==========")

    print(f"Total Income   : Rs. {total_income:,.2f}")
    print(f"Total Expenses : Rs. {total_expense:,.2f}")
    print(f"Current Balance: Rs. {balance:,.2f}")

    print("=======================================")
