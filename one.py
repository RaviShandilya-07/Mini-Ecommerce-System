"""
====================================================
PROJECT: MINI E-COMMERCE SYSTEM
PS NO.: 47
STUDENT NAME: RAVI KUMAR JHA
ERP ID: RU-26-02395
SECTION: A2
COURSE: B.Tech CSE
LANGUAGE: Python 3
MENTOR: Mr. Satyaprakash Sethy
====================================================
"""
import csv
import os

FILE_NAME = "products.txt"

products = []
cart = {}


def load_products():
    global products
    products = []

    if not os.path.exists(FILE_NAME):
        save_products()
        return

    with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            products.append({
                "id": row["id"],
                "name": row["name"],
                "price": float(row["price"]),
                "stock": int(row["stock"])
            })


def save_products():
    with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
        fields = ["id", "name", "price", "stock"]
        writer = csv.DictWriter(file, fieldnames=fields)

        writer.writeheader()
        writer.writerows(products)


def generate_product_id():
    if not products:
        return "P101"

    numbers = [
        int(p["id"][1:])
        for p in products
        if p["id"].startswith("P") and p["id"][1:].isdigit()
    ]

    return f"P{max(numbers, default=100) + 1}"


def add_product():
    name = input("Enter product name: ").strip()

    if not name:
        print("Invalid product name.")
        return

    try:
        price = float(input("Enter product price: "))
        stock = int(input("Enter stock quantity: "))

        if price < 0:
            print("Invalid price. Price cannot be negative.")
            return

        if stock < 0:
            print("Invalid stock quantity.")
            return

        product_id = generate_product_id()

        product = {
            "id": product_id,
            "name": name,
            "price": price,
            "stock": stock
        }

        products.append(product)
        save_products()

        print(f"Product added successfully. ID: {product_id}")

        if stock == 0:
            print(f"Warning: {name} is out of stock.")

    except ValueError:
        print("Please enter valid numeric values.")


def update_product():
    product_id = input("Enter product ID to update: ").upper()

    for product in products:
        if product["id"] == product_id:
            name = input("Enter new name (press Enter to keep old): ").strip()
            price = input("Enter new price (press Enter to keep old): ")
            stock = input("Enter new stock (press Enter to keep old): ")

            try:
                if name:
                    product["name"] = name

                if price:
                    new_price = float(price)
                    if new_price < 0:
                        print("Invalid price.")
                        return
                    product["price"] = new_price

                if stock:
                    new_stock = int(stock)
                    if new_stock < 0:
                        print("Invalid stock.")
                        return
                    product["stock"] = new_stock

                save_products()
                print("Product updated successfully.")
                return

            except ValueError:
                print("Invalid input.")
                return

    print(f"Product {product_id} not found.")


def delete_product():
    product_id = input("Enter product ID to delete: ").upper()

    for product in products:
        if product["id"] == product_id:
            name = product["name"]
            products.remove(product)
            cart.pop(product_id, None)
            save_products()

            print(f"Product '{name}' deleted. Products left: {len(products)}")
            return

    print(f"Product {product_id} not found.")


def view_products():
    if not products:
        print("No products available.")
        return

    print("\n----------- PRODUCT LIST -----------")
    print(f"{'ID':<10}{'NAME':<20}{'PRICE':<12}{'STOCK'}")

    for product in products:
        print(
            f"{product['id']:<10}"
            f"{product['name']:<20}"
            f"{product['price']:<12.2f}"
            f"{product['stock']}"
        )


def add_to_cart():
    product_id = input("Enter product ID: ").upper()

    product = next(
        (p for p in products if p["id"] == product_id),
        None
    )

    if product is None:
        print(f"Product {product_id} not found.")
        return

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            return

        already_added = cart.get(product_id, 0)
        available = product["stock"] - already_added

        if quantity > available:
            print(f"Only {available} unit(s) are available in stock.")
            return

        cart[product_id] = already_added + quantity

        amount = product["price"] * quantity
        print(
            f"{product['name']} x{quantity} "
            f"Amount: {amount:.2f}"
        )

    except ValueError:
        print("Please enter a valid quantity.")


def view_cart():
    if not cart:
        print("Your cart is empty.")
        return

    print("\n----------- YOUR CART -----------")
    total = 0

    for product_id, quantity in cart.items():
        product = next(
            p for p in products if p["id"] == product_id
        )

        amount = product["price"] * quantity
        total += amount

        print(
            f"{product['name']} x{quantity} "
            f"Amount: {amount:.2f}"
        )

    print(f"Cart Total: {total:.2f}")


def checkout():
    if not cart:
        print("Your cart is empty.")
        return

    total = 0

    for product_id, quantity in cart.items():
        product = next(
            (p for p in products if p["id"] == product_id),
            None
        )

        if product is None or quantity > product["stock"]:
            print("Checkout failed. Stock is insufficient.")
            return

        total += product["price"] * quantity

    for product_id, quantity in cart.items():
        product = next(
            p for p in products if p["id"] == product_id
        )
        product["stock"] -= quantity

    save_products()
    cart.clear()

    print(f"Order placed successfully! Total: {total:.2f}")


def admin_menu():
    while True:
        print("\n========== ADMIN MENU ==========")
        print("1. Add Product")
        print("2. Update Product")
        print("3. Delete Product")
        print("4. View Products")
        print("5. Back to Main Menu")

        choice = input("Enter choice: ")

        if choice == "1":
            add_product()
        elif choice == "2":
            update_product()
        elif choice == "3":
            delete_product()
        elif choice == "4":
            view_products()
        elif choice == "5":
            break
        else:
            print("Invalid choice.")


def customer_menu():
    while True:
        print("\n========== CUSTOMER MENU ==========")
        print("1. View Products")
        print("2. Add to Cart")
        print("3. View Cart")
        print("4. Checkout")
        print("5. Back to Main Menu")

        choice = input("Enter choice: ")

        if choice == "1":
            view_products()
        elif choice == "2":
            add_to_cart()
        elif choice == "3":
            view_cart()
        elif choice == "4":
            checkout()
        elif choice == "5":
            break
        else:
            print("Invalid choice.")


def main():
    load_products()

    while True:
        print("\n================================")
        print("       MINI E-COMMERCE SYSTEM")
        print("================================")
        print("1. Admin")
        print("2. Customer")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            admin_menu()
        elif choice == "2":
            customer_menu()
        elif choice == "3":
            print("Thank you for using Mini E-Commerce System!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
