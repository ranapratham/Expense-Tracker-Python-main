# ============================
#      EXPENSE TRACKER
# ============================

expenses = []


# Add Expense
def add_expense():
    try:
        amount = float(input("Enter expense amount: ₹"))

        if amount > 0:
            expenses.append(amount)
            print("✅ Expense added successfully!")
        else:
            print("❌ Amount must be greater than 0.")

    except ValueError:
        print("❌ Please enter a valid amount.")


# View Expenses
def view_expenses():
    if not expenses:
        print("\n📋 No expenses recorded.")

    else:
        print("\n----- Expense List -----")

        for index, expense in enumerate(expenses, start=1):
            print(f"{index}. ₹{expense:.2f}")


# Calculate Total
def show_total():
    total = 0

    for expense in expenses:
        total = total + expense

    print(f"\n💰 Total Spent: ₹{total:.2f}")


# Main Program
while True:

    print("\n========================")
    print("    EXPENSE TRACKER")
    print("========================")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Show Total Spent")
    print("4. Exit")

    choice = input("\nEnter your choice (1-4): ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        show_total()

    elif choice == "4":
        print("\n👋 Thank you for using Expense Tracker!")
        break

    else:
        print("❌ Invalid choice. Please try again.")