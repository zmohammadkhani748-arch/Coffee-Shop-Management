
from Menu import menu

orders = []


def add_order():
    product = input("Enter product name: ").lower()

    if product not in menu:
        print("This product is not available!")
        return

    quantity = int(input("Enter quantity: "))

    if quantity <= 0:
        print("Quantity must be greater than zero!")
        return

    order = {
        "product": product,
        "price": menu[product],
        "quantity": quantity
    }

    orders.append(order)

    print("Order added successfully!")


def show_orders():
    if not orders:
        print("No orders registered yet.")
        return

    print("\n========== Orders ==========")

    for order in orders:
        print("Product:", order["product"])
        print("Price:", order["price"])
        print("Quantity:", order["quantity"])
