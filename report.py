
from expense import transactions


# Monthly Report
def monthly_report():

    print("\n========== MONTHLY REPORT ==========")

    try:
        month = int(input("Enter month (1-12): "))
        year = int(input("Enter year (e.g. 2026): "))

        # Validate month and year
        if month < 1 or month > 12:
            print("Invalid month! Please enter 1-12.")
            return

        if year < 1:
            print("Invalid year!")
            return

        # Initialize totals
        total_income = 0
        total_expense = 0

        income_count = 0
        expense_count = 0

        monthly_transactions = []

        # Filter transactions by month and year
        for transaction in transactions:

            transaction_date = transaction.get("date", "")

            try:
                date_obj = __import__("datetime").datetime.strptime(
                    transaction_date, "%Y-%m-%d"
                )
            except ValueError:
                continue

            if date_obj.month == month and date_obj.year == year:

                monthly_transactions.append(transaction)

                amount = float(transaction["amount"])

                if transaction["type"] == "Income":
                    total_income += amount
                    income_count += 1

                elif transaction["type"] == "Expense":
                    total_expense += amount
                    expense_count += 1

        # Calculate balance
        balance = total_income - total_expense

        # Display report
        print("\n====================================")
        print(f"       MONTHLY REPORT - {month:02d}/{year}")
        print("====================================")

        if not monthly_transactions:
            print("No transactions found for this month.")

        else:
            print(f"Total Transactions : {len(monthly_transactions)}")
            print("------------------------------------")
            print(f"Income Count       : {income_count}")
            print(f"Expense Count      : {expense_count}")
            print("------------------------------------")
            print(f"Total Income       : Rs. {total_income:,.2f}")
            print(f"Total Expenses     : Rs. {total_expense:,.2f}")
            print("------------------------------------")
            print(f"Monthly Balance    : Rs. {balance:,.2f}")
            print("====================================")

            if balance > 0:
                print("Status: You saved money this month!")

            elif balance < 0:
                print("Status: Your expenses exceeded income!")

            else:
                print("Status: Income and expenses are equal.")

        print("====================================")

    except ValueError:
        print("Please enter valid month and year!")
