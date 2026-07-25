import csv

# ==================================================
# Project Information
# ==================================================

APP_NAME = "Personal Expense Tracker"
VERSION = "1.0"
DEVELOPER = "Pratham Pasi"
LANGUAGE = "Python"

# ==================================================
# File Name
# ==================================================

FILE_NAME = "expenses.csv"


# ==================================================
# Display Menu
# ==================================================

def display_menu():
    """Display the main menu."""

    print("\n" + "=" * 40)
    print(f"{APP_NAME:^40}")
    print("=" * 40)
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Search Expenses")
    print("4. Update Expense")
    print("5. Delete Expense")
    print("6. Total Spending")
    print("7. Exit")
    print("=" * 40)

def main():
    """Main function of the program."""

    while True:

        display_menu()

        choice = input("\nEnter your choice (1-7): ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            search_expense()

        elif choice == "4":
            delete_expense()

        elif choice == "5":
            total_spending()

        elif choice == "6":
            update_expense()

        elif choice == "7":
            print("\nThank you for using Personal Expense Tracker!")
            break

        else:
            print("\nInvalid choice! Please try again.")


# ==================================================
# Add Expense
# ==================================================

def add_expense():
    """Add a new expense."""

    category = input("\nEnter expense category: ").strip().title()

    try:
        amount = int(input("\nEnter amount: ₹"))

    except ValueError:
        print("\n❌ Invalid amount! Please enter numbers only.")
        return

    with open(FILE_NAME, "a") as file:
        file.write(f"{category},{amount}\n")

    print("\n✅ Expense added successfully!")

    print(f"Category : {category}")
    print(f"Amount   : ₹{amount}")


# ==================================================
# View Expenses
# ==================================================

def view_expenses():
    """Display all saved expenses."""

    try:

        with open(FILE_NAME, "r") as file:

            print("\n" + "=" * 40)
            print("ALL EXPENSES".center(40))
            print("=" * 40)
            print(f"{'Category':<20}Amount")
            print("=" * 40)

            for line in file:

                category, amount = line.strip().split(",")

                print(f"{category:<20}₹{amount}")

            print("=" * 40)

    except FileNotFoundError:

        print("\nNo expenses found yet!")

# ==================================================
# Search Expense
# ==================================================

def search_expense():
    """Search expenses by category."""

    search_category = input("\nEnter category to search: ").strip().lower()

    found = False

    try:

        with open(FILE_NAME, "r") as file:

            print("\n" + "=" * 40)
            print("SEARCH RESULTS".center(40))
            print("=" * 40)

            for line in file:

                category, amount = line.strip().split(",")

                if category.lower() == search_category:

                    print(f"{category:<20}₹{amount}")

                    found = True

            if not found:

                print("\n❌ Expense not found.")

            print("=" * 40)

    except FileNotFoundError:

        print("\nNo expenses found yet!")


# ==================================================
# Update Expense
# ==================================================

def update_expense():
    """Update an existing expense."""

    old_category = input("\nEnter old category: ").strip().lower()

    try:
        old_amount = int(input("Enter old amount: ₹"))

    except ValueError:
        print("\n❌ Invalid amount!")
        return

    new_category = input("\nEnter new category: ").strip().title()

    try:
        new_amount = int(input("Enter new amount: ₹"))

    except ValueError:
        print("\n❌ Invalid amount!")
        return

    found = False

    try:

        with open(FILE_NAME, "r") as file:

            expenses = file.readlines()

        with open(FILE_NAME, "w") as file:

            for line in expenses:

                category, amount = line.strip().split(",")

                if (
                    category.lower() == old_category
                    and int(amount) == old_amount
                    and not found
                ):

                    file.write(f"{new_category},{new_amount}\n")

                    found = True

                else:

                    file.write(line)

        if found:

            print("\n✅ Expense updated successfully!")

        else:

            print("\n❌ Expense not found.")

    except FileNotFoundError:

        print("\nNo expenses found yet!")


# ==================================================
# Delete Expense
# ==================================================

def delete_expense():
    """Delete a specific expense."""

    delete_category = input("\nEnter category to delete: ").strip().lower()

    try:
        delete_amount = int(input("\nEnter amount to delete: ₹"))

    except ValueError:

        print("\n❌ Invalid amount!")
        return

    found = False

    try:

        with open(FILE_NAME, "r") as file:

            expenses = file.readlines()

        with open(FILE_NAME, "w") as file:

            for line in expenses:

                category, amount = line.strip().split(",")

                if (
                    category.lower() == delete_category
                    and int(amount) == delete_amount
                    and not found
                ):

                    found = True

                else:

                    file.write(line)

        if found:

            print("\n✅ Expense deleted successfully!")

        else:

            print("\n❌ Expense not found.")

    except FileNotFoundError:

        print("\nNo expenses found yet!")


# ==================================================
# Total Spending
# ==================================================

def total_spending():
    """Calculate and display the total spending."""

    total = 0

    try:

        with open(FILE_NAME, "r") as file:

            for line in file:

                category, amount = line.strip().split(",")

                total += int(amount)

        print("\n" + "=" * 40)
        print("TOTAL SPENDING".center(40))
        print("=" * 40)
        print(f"Total Expenses : ₹{total}")
        print("=" * 40)

    except FileNotFoundError:

        print("\nNo expenses found yet!")


# ==================================================
# Main Function
# ==================================================

def main():
    """Main function of the program."""

    while True:

        display_menu()

        choice = input("\nEnter your choice (1-7): ")

        if choice == "1":

            add_expense()

        elif choice == "2":

            view_expenses()

        elif choice == "3":

            search_expense()

        elif choice == "4":

            update_expense()

        elif choice == "5":

            delete_expense()

        elif choice == "6":

            total_spending()

        elif choice == "7":

            print("\nThank you for using Personal Expense Tracker!")
            print("Have a great day! 👋")
            break

        else:

            print("\n❌ Invalid choice! Please try again.")


# ==================================================
# Program Entry Point
# ==================================================

if __name__ == "__main__":
    main()