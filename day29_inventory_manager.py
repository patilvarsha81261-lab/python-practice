# Day 29 - Inventory Management System

inventory = {}


def add_item():
    name = input("Enter item name: ").lower()

    try:
        quantity = int(input("Enter quantity: "))
        price = float(input("Enter price per item: "))

        if quantity < 0 or price < 0:
            print("Quantity and price cannot be negative!")
            return

        if name in inventory:
            inventory[name]["quantity"] += quantity
            inventory[name]["price"] = price
        else:
            inventory[name] = {
                "quantity": quantity,
                "price": price
            }

        print("Item added successfully!")

    except ValueError:
        print("Please enter valid numeric values!")


def show_inventory():
    if not inventory:
        print("Inventory is empty!")
        return

    print("\n--- Inventory ---")

    for name, details in inventory.items():
        print(
            name.title(),
            "| Quantity:", details["quantity"],
            "| Price:", details["price"]
        )


def search_item():
    name = input("Enter item to search: ").lower()

    if name in inventory:
        details = inventory[name]
        print("Item:", name.title())
        print("Quantity:", details["quantity"])
        print("Price:", details["price"])
    else:
        print("Item not found!")


def remove_item():
    name = input("Enter item to remove: ").lower()

    if name in inventory:
        del inventory[name]
        print("Item removed successfully!")
    else:
        print("Item not found!")


def calculate_total_value():
    total = 0

    for details in inventory.values():
        total += details["quantity"] * details["price"]

    print("Total inventory value:", round(total, 2))


while True:
    print("\n===== INVENTORY MANAGER =====")
    print("1. Add item")
    print("2. Show inventory")
    print("3. Search item")
    print("4. Remove item")
    print("5. Calculate total value")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_item()

    elif choice == "2":
        show_inventory()

    elif choice == "3":
        search_item()

    elif choice == "4":
        remove_item()

    elif choice == "5":
        calculate_total_value()

    elif choice == "6":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")