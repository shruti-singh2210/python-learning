
def create_order(orders, products, customers):

    print("\n========== CREATE NEW ORDER ==========")

    try:
        customer_id = int(input("Enter Customer ID: "))

        # Check whether customer exists
        selected_customer = None

        for customer in customers:
            if customer["customer_id"] == customer_id:
                selected_customer = customer
                break

        if selected_customer is None:
            print("Customer not found!")
            return

        print("\nCustomer:", selected_customer["name"])

        product_id = int(input("Enter Product ID: "))

        # Check whether product exists
        selected_product = None

        for product in products:
            if product["product_id"] == product_id:
                selected_product = product
                break

        if selected_product is None:
            print("Product not found!")
            return

        print("\nProduct:", selected_product["name"])
        print("Price:", selected_product["price"])
        print("Available Stock:", selected_product["stock"])

        quantity = int(input("Enter Quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero!")
            return

        if quantity > selected_product["stock"]:
            print("Insufficient stock!")
            return

        total_amount = selected_product["price"] * quantity

        order_id = 1

        for order in orders:
            if order["order_id"] >= order_id:
                order_id = order["order_id"] + 1

        new_order = {
            "order_id": order_id,
            "customer_id": customer_id,
            "items": [
                {
                    "product_id": product_id,
                    "product_name": selected_product["name"],
                    "quantity": quantity,
                    "price": selected_product["price"]
                }
            ],
            "total_amount": total_amount,
            "status": "Placed"
        }

        orders.append(new_order)

        # Reduce product stock
        selected_product["stock"] -= quantity

        print("\nOrder placed successfully!")
        print("Order ID:", order_id)
        print("Total Amount:", total_amount)

    except ValueError:
        print("Please enter valid numeric values!")





def view_orders(orders):

    print("\n========== ALL ORDERS ==========")

    if not orders:
        print("No orders available!")
        return

    for order in orders:

        print("\n--------------------------------")
        print("Order ID      :", order["order_id"])
        print("Customer ID   :", order["customer_id"])
        print("Order Status  :", order["status"])
        print("Total Amount  :", order["total_amount"])

        print("\nPurchased Products:")

        for item in order["items"]:
            print("  Product ID  :", item["product_id"])
            print("  Product Name:", item["product_name"])
            print("  Quantity    :", item["quantity"])
            print("  Price       :", item["price"])
            print("  Subtotal    :", item["price"] * item["quantity"])

    print("\n--------------------------------")




def search_order(orders):

    print("\n========== SEARCH ORDER ==========")

    try:
        search_id = int(input("Enter Order ID: "))

        for order in orders:

            if order["order_id"] == search_id:

                print("\nOrder Found!")
                print("--------------------------------")
                print("Order ID     :", order["order_id"])
                print("Customer ID  :", order["customer_id"])
                print("Order Status :", order["status"])
                print("Total Amount :", order["total_amount"])

                print("\nPurchased Products:")

                for item in order["items"]:
                    print("--------------------------------")
                    print("Product ID   :", item["product_id"])
                    print("Product Name :", item["product_name"])
                    print("Quantity     :", item["quantity"])
                    print("Price        :", item["price"])
                    print("Subtotal     :", item["price"] * item["quantity"])

                print("--------------------------------")
                return

        print("Order not found!")

    except ValueError:
        print("Please enter a valid numeric Order ID.")




def update_order_status(orders):

    print("\n========== UPDATE ORDER STATUS ==========")

    try:
        search_id = int(input("Enter Order ID: "))

        for order in orders:

            if order["order_id"] == search_id:

                current_status = order["status"]

                print("\nCurrent Status:", current_status)

                allowed_transitions = {
                    "Placed": ["Shipped", "Cancelled"],
                    "Shipped": ["Delivered", "Cancelled"],
                    "Delivered": [],
                    "Cancelled": []
                }

                allowed_statuses = allowed_transitions[current_status]

                if not allowed_statuses:
                    print("No further status updates are allowed!")
                    return

                print("\nAvailable Status Updates:")

                for index, status in enumerate(allowed_statuses, start=1):
                    print(f"{index}. {status}")

                choice = input("Select new status: ")

                try:
                    choice = int(choice)
                except ValueError:
                    print("Please enter a valid choice!")
                    return

                if choice < 1 or choice > len(allowed_statuses):
                    print("Invalid choice!")
                    return

                new_status = allowed_statuses[choice - 1]

                order["status"] = new_status

                print("\nOrder status updated successfully!")
                print("New Status:", order["status"])

                return

        print("Order not found!")

    except ValueError:
        print("Please enter a valid numeric Order ID.")





def cancel_order(orders, products):

    print("\n========== CANCEL ORDER ==========")

    try:
        search_id = int(input("Enter Order ID to cancel: "))

        for order in orders:

            if order["order_id"] == search_id:

                print("\nOrder Found!")
                print("Order ID:", order["order_id"])
                print("Current Status:", order["status"])

                if order["status"] == "Cancelled":
                    print("This order is already cancelled!")
                    return

                if order["status"] == "Delivered":
                    print("Delivered orders cannot be cancelled!")
                    return

                confirm = input(
                    "Are you sure you want to cancel? (yes/no): "
                ).strip().lower()

                if confirm != "yes":
                    print("Cancellation stopped!")
                    return

                # Restore stock for every product in the order
                for item in order["items"]:

                    for product in products:

                        if product["product_id"] == item["product_id"]:
                            product["stock"] += item["quantity"]
                            break

                order["status"] = "Cancelled"

                print("\nOrder cancelled successfully!")
                print("Product stock restored!")

                return

        print("Order not found!")

    except ValueError:
        print("Please enter a valid numeric Order ID.")
