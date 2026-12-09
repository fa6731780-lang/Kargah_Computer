# "product name":Amount of that product
inventory = {
    "laptop": 10,
    "mouse": 50,
    "keyboard": 30,
}
# Select the operation:
while True:
    print("\nChoise the operation you want=")
    print("1. Show me the inventory list")
    print("2. add a new product")
    print("3. Updating the quantity of a product")
    print("4. delete a product")

    choice = input("Enter the name the operation you want from 1 to 4: ")
    if choice == "1":
        print("The inventory of Shopping Center is:")
        for name, count in inventory.items():
            print(f"The amount of {name.capitalize()} is: {count}")

    elif choice == "2":
        name = input("Name of the new product is: ").strip().lower()
        if name in inventory:
            print("This product is already in the inventory.")
        else:
            count = input("Amount: ")
            if count.isdigit():
                inventory[name] = int(count)
                print("The new product added to the inventory.")
            else:
                print("The quantity must be a number!")

    elif choice == "3":
        name = input("Name of the product: ").strip().lower()
        if name in inventory:
            count = input("New amount: ")
            if count.isdigit():
                inventory[name] = int(count)
                print("amount upgreated.")
            else:
                print("The quantity must be a number!")
        else:
            print("This product isn't in inventory.")

    elif choice == "4":
        name = input("Name of the prouct you want to delete: ").strip().lower()
        if name in inventory:
            del inventory[name]
            print("Product deleted.")
        else:
            print("This product isn't in inventory!")

    else:
        print("The operation is invalid!")
    again = input("\nDo you want to perform another operation(Yes or No) ").strip()
    if again != "بله" and again.lower() != "yes":
        break
product = input("\nWhich product on the list do you want?").strip().lower()

if product in inventory:
    print(f"The product {product} is in the Shop and its quantity is {inventory[product]}.")
else:
    print(f"The product {product} isn't in the Shop.")

print("\nThe final inventory of the Shop:")
if inventory:
    for name, count in inventory.items():
        print(f"The amount of {name.capitalize()} is: {count}")
else:
    print("The inventory is empty.")
