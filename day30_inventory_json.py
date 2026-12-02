# Day 30 - Inventory Management System with JSON

import json
import os

FILE_NAME = "inventory.json"

# Load inventory from file
def load_inventory():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except json.JSONDecodeError:
            return {}
    return {}


# Save inventory to file
def save_inventory():
    with open(FILE_NAME, "w") as file:
        json.dump(inventory, file, indent=4)


# Add item
def add_item():
    name = input("Enter item name: ").lower()

    try:
        quantity = int(input("Enter quantity: "))
        price = float(input("Enter price: "))

        if quantity < 0 or price < 0:
            print("Values cannot be negative!")
            return

        if name in inventory:
            inventory[name]["quantity"] += quantity
            inventory[name]["price"] = price
        else:
            inventory[name] = {
                "quantity": quantity,
                "price": price
            }

        save_inventory()
        print("Item added successfully!")

    except ValueError:
        print("Please enter valid numbers!")


# Display inventory
def show_inventory():
    if not inventory:
        print("Inventory is empty!")
        return

    print("\n--- INVENTORY ---")

    for name, details in inventory.items():
        print(
            name.title(),
            "| Quantity:", details["quantity"],
            "| Price:", details["price"]
        )


# Search item
def search_item():
    name = input("Enter item name: ").lower()

    if name in inventory:
        print("Item found:", inventory[name])
    else:
        print("Item not found!")


# Remove item
def remove_item():
    name = input("Enter item name: ").lower()

    if name in inventory:
        del inventory[name]
        save_inventory()
        print("Item removed!")
    else:
        print("Item not found!")


# Low stock alert
def low_stock():
    print("\n--- LOW STOCK ITEMS ---")

    found = False

    for name, details in inventory.items():
        if details["quantity"] <= 5:
            print(name.title(), "- Only", details["quantity"], "left")
            found = True

    if not found:
        print("No low-stock items!")


# Main program
inventory = load_inventory()

while True:
    print("\n===== INVENTORY MANAGER =====")
    print("1. Add item")
    print("2. Show inventory")
    print("3. Search item")
    print("4. Remove item")
    print("5. Low stock alert")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_item()

    elif choice == "2":
        show_inventory()

    elif choice == "3":
        search_item()

    elif choice == "4":
        remove_item()

    elif choice == "5":
        low_stock()

    elif choice == "6":
        save_inventory()
        print("Inventory saved. Goodbye!")
        break

    else:
        print("Invalid choice!")