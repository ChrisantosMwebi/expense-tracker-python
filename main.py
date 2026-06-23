import json
import time
from datetime import datetime


# -----------------------------
# FUNCTIONS
# -----------------------------

def load_expenses():  # Loads expenses safely
    try:
        with open("expenses.json","r") as file:
            expenses = json.load(file)

            if not isinstance(expenses,list):
                return []
            return expenses

    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_expenses(data):
    with open("expenses.json","w") as file:
        json.dump(data,file,indent=4)


def date_input(): #Safely accepts date in correct format
    while True:
        user_input = input("Enter date (YYYY-MM-DD): ")
        try:
            valid_date = datetime.strptime(user_input,"%Y-%m-%d").date()
            return valid_date
        except ValueError:
            print("Incorrect date format! eg (2023-01-05)")


def required_input(prompt):  #Safely accepts prompt
    while True:
        value = input(prompt).strip()
        if value:
            return value
        else:
            print("The field cannot be empty. Please enter a value.")


def amount_input():
    while True:
        try:
            amount = round(float(input("Enter amount: ")),2)
            return amount
        except ValueError:
            print("Invalid input, amount must be a number. eg 23")


def add_expenses(expenses):  # Adds a number of expenses
    data = load_expenses()

    for i in range(expenses):

        print(f"\nExpense {i+1}")

        description = required_input("Enter description (eg Uber ride): ")
        amount = amount_input()
        category = required_input("Enter category (eg Transport): ")
        category = category.lower()
        expense_date = date_input()

        new_expense = {
            "description": description,
            "amount": amount,
            "category": category,
            "date": expense_date.strftime("%Y-%m-%d")
        }

        data.append(new_expense)

    save_expenses(data)

    print("\nExpenses list updated ✅")


def view_expenses():

    expenses = load_expenses()

    if not expenses:
        print("\nNo expenses recorded.\n")
        return

    print("\n------ EXPENSE LIST ------\n")

    for expense in expenses:

        print(
            f"Date: {expense['date']} | "
            f"Category: {expense['category']} | "
            f"Amount: {expense['amount']} | "
            f"Description: {expense['description']}"
        )


def total_expenses():

    expenses = load_expenses()

    total = 0

    for expense in expenses:
        total += expense["amount"]

    print("\nTotal expenditure:", total)


#  Spending by category
def category_summary():

    expenses = load_expenses()

    summary = {}

    for expense in expenses:

        category = expense["category"]
        amount = expense["amount"]

        if category not in summary:
            summary[category] = 0

        summary[category] += amount

    print("\n------ CATEGORY SUMMARY ------\n")

    for category,total in summary.items():
        print(category,":",total)

# MAIN FUNCTION

def main():
    while True:
        print(
        "\nMENU\n"
        "1. Add expenses\n"
        "2. View expenses\n"
        "3. Show total expenditure\n"
        "4. Category summary\n"
        "5. Exit\n"
        )
        try:
            user_input = int(input("Enter option here: "))
            
        except:
            print("Please enter a number.")
            

        if user_input == 1:
            try:
                expenses = int(input("Enter number of expenses to be added: "))
                add_expenses(expenses)
            except ValueError:
                print("Enter a valid number")
                continue
        elif user_input == 2:
            view_expenses()

        elif user_input == 3:
            total_expenses()

        elif user_input == 4:
            category_summary()

        elif user_input == 5:

            print("Exiting program...")
            time.sleep(2)
            print("Thank you")
            break
        else:
            print("Invalid input. Choose 1-5.")

main()