from analytics import (
    group_expenses_by_category,
    largest_transaction,
    total_expense,
    total_income,
)
from exceptions import FinsightError
from storage import delete_transaction, get_all_transactions, get_transaction
from transactions import create_transaction


def print_menu() -> None:
    print("\nMenu")
    print("1. Add a transaction")
    print("2. View all transactions")
    print("3. Search for a transaction by ID")
    print("4. Delete a transaction by ID")
    print("5. View total income")
    print("6. View total expenses")
    print("7. View expenses by category")
    print("8. View largest transaction")
    print("9. Exit")


def prompt_name() -> str:
    while True:
        name = input("Enter your name: ").strip()
        if name and all(part.isalpha() for part in name.split()):
            return name
        print("Invalid input. Please enter a valid name containing only letters.")


def prompt_int(prompt: str) -> int:
    while True:
        raw = input(prompt).strip()
        try:
            return int(raw)
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def prompt_choice() -> int:
    while True:
        choice = prompt_int("Please select an option (1-9): ")
        if 1 <= choice <= 9:
            return choice
        print("Invalid choice. Please select a valid option (1-9).")


def main() -> None:
    name = prompt_name()
    print(f"Hello, {name}! Welcome to FinSight.")

    next_id = 9877

    while True:
        print_menu()
        choice = prompt_choice()

        if choice == 9:
            break

        try:
            if choice == 1:
                raw_amount = input("Enter the amount of the transaction: ").strip()
                try:
                    amount = float(raw_amount)
                except ValueError:
                    # Pass invalid raw text straight to the validator or reject cleanly
                    amount = raw_amount  # type: ignore[assignment]

                category = input("Enter the category of the transaction: ")
                transaction_type = input(
                    "Enter the type of the transaction (income, expense): "
                )
                result = create_transaction(next_id, amount, category, transaction_type)
                next_id += 1
                print(f"Transaction added successfully: {result}")

            elif choice == 2:
                print("All transactions:")
                print(get_all_transactions())

            elif choice == 3:
                search_id = prompt_int("Enter the transaction ID to search: ")
                print(f"Transaction found: {get_transaction(search_id)}")

            elif choice == 4:
                delete_id = prompt_int("Enter the transaction ID to delete: ")
                delete_transaction(delete_id)
                print(f"Transaction with ID {delete_id} deleted successfully.")

            elif choice == 5:
                print(f"Total income: {total_income(get_all_transactions())}")

            elif choice == 6:
                print(f"Total expenses: {total_expense(get_all_transactions())}")

            elif choice == 7:
                category_totals = group_expenses_by_category(get_all_transactions())
                print("Expenses by category:")
                for category, total in category_totals.items():
                    print(f"  {category}: {total}")

            elif choice == 8:
                largest = largest_transaction(get_all_transactions())
                if largest is not None:
                    print(f"Largest transaction: {largest}")
                else:
                    print("No transactions found.")

        except FinsightError as err:
            print(f"Error: {err}")

    print("\nAll transactions:")
    print(get_all_transactions())


if __name__ == "__main__":
    main()