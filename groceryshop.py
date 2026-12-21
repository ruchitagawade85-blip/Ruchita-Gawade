stock = {
    "Rice": 50,
    "Sugar": 30,
    "Milk": 20
}

while True:
    print("\n1. View Stock")
    print("2. Place Order")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        print("Available Stock:", stock)

    elif choice == "2":
        item = input("Enter product name: ")
        if item in stock:
            qty = int(input("Enter quantity: "))

            if qty > 0 and qty <= stock[item]:
                stock[item] -= qty
                print("Order successful!")
                print("Remaining Stock:", stock[item])
            else:
                print("Not enough stock!")
        else:
            print("Product not found!")

    elif choice == "3":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")