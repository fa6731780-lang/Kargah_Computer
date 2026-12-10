products = {
    "101": {"name": "Notebook", "price": 25000, "stock": 40},
    "102": {"name": "Pen", "price": 8000, "stock": 100},
    "103": {"name": "Pencil", "price": 5000, "stock": 3},
}
sales = []
LOW_STOCK_LIMIT = 5

while True:
    print("\n===== MAIN MENU =====")
    print("1. Show inventory")
    print("2. Add product")
    print("3. Increase stock")
    print("4. Delete product")
    print("5. Search product")
    print("6. New sale")
    print("7. Sales report")
    print("8. Low stock products")
    print("0. Exit")
    choice = input("Choice: ").strip()

    if choice == "0":
        print("Goodbye!")
        break

    elif choice == "1":
        if not products:
            print("Inventory is empty.")
        else:
            print(f"\n{'Code':<6}{'Name':<15}{'Price':<12}{'Stock':<8}")
            print("-" * 41)
            for code, p in products.items():
                warn = " (LOW)" if p["stock"] <= LOW_STOCK_LIMIT else ""
                print(f"{code:<6}{p['name']:<15}{p['price']:<12,}{p['stock']:<8}{warn}")

    elif choice == "2":
        code = input("Product code: ").strip()
        if code in products:
            print("This code already exists.")
            continue
        name = input("Product name: ").strip()
        price = input("Price: ")
        stock = input("Initial stock: ")
        if not price.isdigit() or not stock.isdigit():
            print("Price and stock must be numbers.")
            continue
        products[code] = {"name": name, "price": int(price), "stock": int(stock)}
        print(f"Product '{name}' added.")

    elif choice == "3":
        code = input("Product code: ").strip()
        if code not in products:
            print("Product not found.")
            continue
        amount = input("Quantity to add: ")
        if not amount.isdigit():
            print("Please enter a valid number.")
            continue
        products[code]["stock"] += int(amount)
        print(f"New stock: {products[code]['stock']}")

    elif choice == "4":
        code = input("Product code to delete: ").strip()
        if code in products:
            name = products[code]["name"]
            del products[code]
            print(f"'{name}' deleted.")
        else:
            print("Product not found.")

    elif choice == "5":
        word = input("Part of product name: ").strip().lower()
        found = False
        for code, p in products.items():
            if word in p["name"].lower():
                print(f"{code} - {p['name']} | Price: {p['price']:,} | Stock: {p['stock']}")
                found = True
        if not found:
            print("Nothing found.")

    elif choice == "6":
        cart = []
        while True:
            code = input("Product code (press Enter to finish): ").strip()
            if code == "":
                break
            if code not in products:
                print("Product not found.")
                continue
            qty = input("Quantity: ")
            if not qty.isdigit() or int(qty) == 0:
                print("Invalid quantity.")
                continue
            qty = int(qty)
            if qty > products[code]["stock"]:
                print(f"Not enough stock. Current stock: {products[code]['stock']}")
                continue
            products[code]["stock"] -= qty
            cart.append({"name": products[code]["name"],
                         "qty": qty, "price": products[code]["price"]})
            print(f"{qty} x '{products[code]['name']}' added to invoice.")

        if not cart:
            print("No invoice created.")
            continue

        total = 0
        for item in cart:
            total += item["qty"] * item["price"]
        invoice = {"id": len(sales) + 1, "items": cart, "total": total}
        sales.append(invoice)

        print(f"\n--- Invoice #{invoice['id']} ---")
        for item in cart:
            print(f"{item['name']} x {item['qty']} = {item['qty'] * item['price']:,}")
        print(f"Total: {total:,}")

    elif choice == "7":
        if not sales:
            print("No sales yet.")
            continue
        income = 0
        sold_count = {}
        for inv in sales:
            print(f"\n--- Invoice #{inv['id']} ---")
            for item in inv["items"]:
                print(f"{item['name']} x {item['qty']} = {item['qty'] * item['price']:,}")
                sold_count[item["name"]] = sold_count.get(item["name"], 0) + item["qty"]
            print(f"Total: {inv['total']:,}")
            income += inv["total"]

        print("\n=== SUMMARY ===")
        print(f"Number of invoices: {len(sales)}")
        print(f"Total income: {income:,}")
        print("Best sellers:")

        best = list(sold_count.items())
        for i in range(len(best)):
            for j in range(len(best) - 1 - i):
                if best[j][1] < best[j + 1][1]:
                    best[j], best[j + 1] = best[j + 1], best[j]
        for name, qty in best:
            print(f"  {name}: {qty} units")

    elif choice == "8":
        low = []
        for p in products.values():
            if p["stock"] <= LOW_STOCK_LIMIT:
                low.append(p["name"])
        print("Low stock products: " + (", ".join(low) if low else "None"))

    else:
        print("Invalid option.")
