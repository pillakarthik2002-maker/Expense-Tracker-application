import csv

# Add Expense
def add_expense():
    desc = input("Enter expense description: ")
    amount = input("Enter amount: ")

    with open("expenses.csv", "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([desc, amount])

    print("Expense Added Successfully!\n")


# View Expenses
def view_expenses():
    try:
        with open("expenses.csv", "r") as f:
            reader = csv.reader(f)
            print("\nAll Expenses:")
            for row in reader:
                print(f"{row[0]} - ₹{row[1]}")
    except FileNotFoundError:
        print("No expenses found.\n")


# Total Expense
def total_expense():
    total = 0
    try:
        with open("expenses.csv", "r") as f:
            reader = csv.reader(f)
            for row in reader:
                total += float(row[1])

        print(f"\nTotal Expense: ₹{total}\n")
    except FileNotFoundError:
        print("No expenses found.\n")


# Menu
while True:
    print("==== Expense Tracker ====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expense")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        total_expense()
    elif choice == "4":
        print("Exiting Program...")
        break
    else:
        print("Invalid Choice\n")