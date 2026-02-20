import json

def update_inventory(product_name, quantity):
    try:
        with open("inventory.json", "r") as file:
            inventory = json.load(file)

        inventory[product_name] = quantity

        with open("inventory.json", "w") as file:
            json.dump(inventory, file)

    except FileNotFoundError:
        print("File not found")
    except json.JSONDecodeError:
        print("Invalid JSON format")

update_inventory("Laptop", 15)
