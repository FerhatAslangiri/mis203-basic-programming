products = {
    "P01": {"name": "Laptop", "price": 25000, "stock": 10},
    "P02": {"name": "Mouse", "price": 500, "stock": 20},
    "P03": {"name": "Keyboard", "price": 1000, "stock": 15}
}

while True:
    print("\n1. Show Stock")
    print("2. Sell Items")
    print("3. Restock Items")
    print("4. Print Report")
    print("5. Exit")

    choice = input("Choose: ").strip()

    if choice == "1":
        for code, info in products.items():
            print(f"{code}: {info['name']} - Stock: {info['stock']}")

    elif choice == "2":
        code = input("Product code: ").strip().upper()
        if code in products:
            try:
                amount = int(input("Quantity: "))
                if amount > 0 and products[code]["stock"] >= amount:
                    products[code]["stock"] -= amount
                    print("Sale successful!")
                else:
                    print("Not enough stock or invalid quantity!")
            except ValueError:
                print("Please enter a valid number!")
        else:
            print("Invalid product code!")

    elif choice == "3":
        code = input("Product code: ").strip().upper()
        if code in products:
            try:
                amount = int(input("Quantity: "))
                if amount > 0:
                    products[code]["stock"] += amount
                    print("Restock successful!")
                else:
                    print("Quantity must be greater than 0!")
            except ValueError:
                print("Please enter a valid number!")
        else:
            print("Product not found!")

    elif choice == "4":
        print("\n--- INVENTORY REPORT ---")
        for code, p in products.items():
            total_value = p["price"] * p["stock"]
            print(f"{code} | {p['name']} | Price: {p['price']} | Stock: {p['stock']} | Total Value: {total_value}")

    elif choice == "5":
        print("Exiting...")
        break

    else:
        print("Invalid choice! Please select 1-5.")
