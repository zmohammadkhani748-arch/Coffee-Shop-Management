
from Order import orders


def calculate_total():
    total = 0

    for order in orders:
        total += order["price"] * order["quantity"]

    return total


def calculate_discount(total):
    if total > 1000000:
        return total * 0.10

    return 0


def print_invoice():
    if not orders:
        print("No orders to print!")
        return

    print("\n========== Invoice ==========")

    for order in orders:
        amount = order["price"] * order["quantity"]

        print("Product:", order["product"])
        print("Quantity:", order["quantity"])
        print("Amount:", amount, "Toman")

    total = calculate_total()
    discount = calculate_discount(total)
    final_amount = total - discount

    print("-----------------------------")
    print("Total:", total, "Toman")
    print("Discount:", discount, "Toman")
    print("Final Amount:", final_amount, "Toman")
    print("=============================")
