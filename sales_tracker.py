import json
from pathlib import Path

DATA_FILE = Path("business_data.json")

if DATA_FILE.exists():
    with DATA_FILE.open("r") as file:
        data = json.load(file)
else:
    data = {"sales": [], "expenses": []}


def save_data():
    with DATA_FILE.open("w") as file:
        json.dump(data, file, indent=2)


def enter_amounts(category):
    while True:
        entry = input(
            f"Enter a {category[:-1]} amount (or type 'done' to finish): "
        )

        if entry.lower() == "done":
            break

        try:
            amount = float(entry)
        except ValueError:
            print("Please enter a number, like 25 or 25.50.")
            continue

        if amount < 0:
            print("Amount can't be negative.")
            continue

        data[category].append(amount)
        save_data()
        print("Saved!")


def show_summary():
    revenue = sum(data["sales"])
    expenses = sum(data["expenses"])
    profit = revenue - expenses

    print("\nBusiness Summary")
    print(f"Number of sales: {len(data['sales'])}")
    print(f"Total revenue: ${revenue:.2f}")
    print(f"Total expenses: ${expenses:.2f}")
    print(f"Profit: ${profit:.2f}")


while True:
    print("\nBusiness Tracker")
    print("1. Enter sales")
    print("2. Enter expenses")
    print("3. View summary")
    print("4. View number of expenses")
    print("5. Quit")

    choice = input("Choose an option: ")

    if choice == "1":
        enter_amounts("sales")
    elif choice == "2":
        enter_amounts("expenses")
    elif choice == "3":
        show_summary()
    elif choice == "4":
        print(f"Number of expenses: {len(data['expenses'])}")
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Please choose 1, 2, 3, 4, or 5.")