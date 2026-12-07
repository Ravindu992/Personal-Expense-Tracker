
import csv
from datetime import datetime
from pathlib import Path

from expense import transactions

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter


# Export folder
EXPORT_FOLDER = Path(__file__).with_name("exports")


# Get transactions for selected month
def get_monthly_transactions(month, year):

    monthly_transactions = []

    for transaction in transactions:

        try:
            transaction_date = datetime.strptime(
                transaction["date"], "%Y-%m-%d"
            )

            if transaction_date.month == month and transaction_date.year == year:
                monthly_transactions.append(transaction)

        except (ValueError, KeyError, TypeError):
            continue

    return monthly_transactions


# Calculate monthly summary
def calculate_summary(monthly_transactions):

    total_income = 0
    total_expense = 0
    income_count = 0
    expense_count = 0

    for transaction in monthly_transactions:

        amount = float(transaction["amount"])

        if transaction["type"] == "Income":
            total_income += amount
            income_count += 1

        elif transaction["type"] == "Expense":
            total_expense += amount
            expense_count += 1

    balance = total_income - total_expense

    return {
        "total_income": total_income,
        "total_expense": total_expense,
        "balance": balance,
        "income_count": income_count,
        "expense_count": expense_count,
        "transaction_count": len(monthly_transactions)
    }


# Get month and year from user
def get_export_period():

    try:
        month = int(input("Enter month (1-12): "))
        year = int(input("Enter year (e.g. 2026): "))

        if month < 1 or month > 12:
            print("Invalid month! Please enter 1-12.")
            return None

        if year < 1:
            print("Invalid year!")
            return None

        return month, year

    except ValueError:
        print("Please enter valid month and year!")
        return None


# Export CSV Report
def export_csv(monthly_transactions, summary, month, year):

    try:
        EXPORT_FOLDER.mkdir(parents=True, exist_ok=True)

        file_path = EXPORT_FOLDER / f"monthly_report_{year}_{month:02d}.csv"

        with open(file_path, "w", newline="", encoding="utf-8-sig") as file:

            writer = csv.writer(file)

            writer.writerow(["PERSONAL EXPENSE TRACKER"])
            writer.writerow(["Monthly Report", f"{month:02d}/{year}"])
            writer.writerow([])

            writer.writerow([
                "No.",
                "Date",
                "Type",
                "Category",
                "Description",
                "Amount"
            ])

            for index, transaction in enumerate(monthly_transactions, start=1):

                writer.writerow([
                    index,
                    transaction["date"],
                    transaction["type"],
                    transaction["category"],
                    transaction["description"],
                    transaction["amount"]
                ])

            writer.writerow([])
            writer.writerow(["MONTHLY SUMMARY"])
            writer.writerow(["Total Transactions", summary["transaction_count"]])
            writer.writerow(["Income Count", summary["income_count"]])
            writer.writerow(["Expense Count", summary["expense_count"]])
            writer.writerow(["Total Income", summary["total_income"]])
            writer.writerow(["Total Expenses", summary["total_expense"]])
            writer.writerow(["Monthly Balance", summary["balance"]])

        print("\nCSV report exported successfully!")
        print("File location:", file_path)

    except OSError as error:
        print("Error exporting CSV:", error)


# Export Excel Report
def export_excel(monthly_transactions, summary, month, year):

    try:
        EXPORT_FOLDER.mkdir(parents=True, exist_ok=True)

        file_path = EXPORT_FOLDER / f"monthly_report_{year}_{month:02d}.xlsx"

        workbook = Workbook()

        # Transactions sheet
        sheet = workbook.active
        sheet.title = "Transactions"

        sheet.append(["PERSONAL EXPENSE TRACKER"])
        sheet.append([f"Monthly Report - {month:02d}/{year}"])
        sheet.append([])

        headers = [
            "No.",
            "Date",
            "Type",
            "Category",
            "Description",
            "Amount"
        ]

        sheet.append(headers)

        for index, transaction in enumerate(monthly_transactions, start=1):

            sheet.append([
                index,
                transaction["date"],
                transaction["type"],
                transaction["category"],
                transaction["description"],
                float(transaction["amount"])
            ])

        # Format title
        sheet["A1"].font = Font(size=16, bold=True)
        sheet["A2"].font = Font(size=12, bold=True)

        # Format table header
        for cell in sheet[4]:
            cell.font = Font(bold=True, color="FFFFFF")
            cell.fill = PatternFill(
                start_color="1F4E78",
                end_color="1F4E78",
                fill_type="solid"
            )
            cell.alignment = Alignment(horizontal="center")

        # Format amount column
        for row in range(5, sheet.max_row + 1):
            sheet.cell(row=row, column=6).number_format = '#,##0.00'

        # Set column widths
        widths = [10, 15, 15, 20, 35, 18]

        for index, width in enumerate(widths, start=1):
            sheet.column_dimensions[
                get_column_letter(index)
            ].width = width

        sheet.freeze_panes = "A5"
        sheet.auto_filter.ref = f"A4:F{sheet.max_row}"

        # Summary sheet
        summary_sheet = workbook.create_sheet("Summary")

        summary_sheet.append(["MONTHLY FINANCIAL SUMMARY"])
        summary_sheet.append([f"Month: {month:02d}/{year}"])
        summary_sheet.append([])

        summary_data = [
            ["Description", "Amount"],
            ["Total Transactions", summary["transaction_count"]],
            ["Income Count", summary["income_count"]],
            ["Expense Count", summary["expense_count"]],
            ["Total Income", summary["total_income"]],
            ["Total Expenses", summary["total_expense"]],
            ["Monthly Balance", summary["balance"]]
        ]

        for row in summary_data:
            summary_sheet.append(row)

        summary_sheet["A1"].font = Font(size=16, bold=True)

        for cell in summary_sheet[4]:
            cell.font = Font(bold=True, color="FFFFFF")
            cell.fill = PatternFill(
                start_color="1F4E78",
                end_color="1F4E78",
                fill_type="solid"
            )

        for row in range(8, 11):
            summary_sheet.cell(row=row, column=2).number_format = '#,##0.00'

        summary_sheet.column_dimensions["A"].width = 25
        summary_sheet.column_dimensions["B"].width = 20

        workbook.save(file_path)

        print("\nExcel report exported successfully!")
        print("File location:", file_path)

    except OSError as error:
        print("Error exporting Excel:", error)


# Main Export Menu
def export_report():

    print("\n========== EXPORT REPORT ==========")
    print("1. Export CSV Report")
    print("2. Export Excel Report")
    print("3. Back to Main Menu")

    choice = input("Enter your choice (1-3): ").strip()

    if choice == "3":
        return

    if choice not in ["1", "2"]:
        print("Invalid choice!")
        return

    period = get_export_period()

    if period is None:
        return

    month, year = period

    monthly_transactions = get_monthly_transactions(month, year)

    if not monthly_transactions:
        print("No transactions found for this month!")
        return

    summary = calculate_summary(monthly_transactions)

    if choice == "1":

        export_csv(
            monthly_transactions,
            summary,
            month,
            year
        )

    elif choice == "2":

        export_excel(
            monthly_transactions,
            summary,
            month,
            year
        )
