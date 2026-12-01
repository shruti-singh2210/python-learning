
def add_product(products):

    print("ADD NEW PRODUCT")

    try:
        product_id = int(input("Enter Product ID: "))


        for product in products:
            if product["product_id"] == product_id:
                print("Product ID already exists!")
                return

        name = input("Enter Product Name: ")
        category = input("Enter Product Category: ")
        price = float(input("Enter Product Price: "))
        stock = int(input("Enter Available Stock: "))

        if price <= 0:
            print("Price must be greater than zero!")
            return

        if stock < 0:
            print("Stock cannot be negative!")
            return

        new_product = {
            "product_id": product_id,
            "name": name,
            "category": category,
            "price": price,
            "stock": stock
        }

        products.append(new_product)

        print("\nProduct added successfully!")

    except ValueError:
        print("Invalid input! Please enter valid numbers for ID, price and stock.")


def view_products(products):

    print(" ALL PRODUCTS ")

    if not products:
        print("No products available!")
        return

    for product in products:
        print("--------------------------------")
        print("Product ID :", product["product_id"])
        print("Name       :", product["name"])
        print("Category   :", product["category"])
        print("Price      :", product["price"])
        print("Stock      :", product["stock"])

    print("--------------------------------")


def search_product(products):

    print("SEARCH PRODUCT")

    try:
        search_id = int(input("Enter Product ID to search: "))

        for product in products:

            if product["product_id"] == search_id:

                print("\nProduct Found!")
                print("----------------------------")
                print("Product ID :", product["product_id"])
                print("Name       :", product["name"])
                print("Category   :", product["category"])
                print("Price      :", product["price"])
                print("Stock      :", product["stock"])

                return

        print("Product not found!")

    except ValueError:
        print("Please enter a valid numeric Product ID.")



def update_product(products):

    print("\n========== UPDATE PRODUCT ==========")

    try:
        search_id = int(input("Enter Product ID to update: "))

        for product in products:

            if product["product_id"] == search_id:

                print("\nProduct Found!")
                print("Product Name:", product["name"])
                print("Current Price:", product["price"])
                print("Current Stock:", product["stock"])

                print("\nWhat would you like to update?")
                print("1. Update Price")
                print("2. Update Stock")
                print("3. Update Both")

                choice = input("Enter your choice: ")

                if choice == "1":
                    new_price = float(input("Enter new price: "))

                    if new_price <= 0:
                        print("Price must be greater than zero!")
                        return

                    product["price"] = new_price
                    print("Price updated successfully!")

                elif choice == "2":
                    new_stock = int(input("Enter new stock: "))

                    if new_stock < 0:
                        print("Stock cannot be negative!")
                        return

                    product["stock"] = new_stock
                    print("Stock updated successfully!")

                elif choice == "3":
                    new_price = float(input("Enter new price: "))
                    new_stock = int(input("Enter new stock: "))

                    if new_price <= 0 or new_stock < 0:
                        print("Invalid price or stock!")
                        return

                    product["price"] = new_price
                    product["stock"] = new_stock

                    print("Price and stock updated successfully!")

                else:
                    print("Invalid choice!")

                return

        print("Product not found!")

    except ValueError:
        print("Please enter valid numeric values!")



def delete_product(products):

    print("\n========== DELETE PRODUCT ==========")

    try:
        search_id = int(input("Enter Product ID to delete: "))

        for index, product in enumerate(products):

            if product["product_id"] == search_id:

                print("\nProduct Found!")
                print("Name:", product["name"])
                print("Price:", product["price"])

                confirm = input("Are you sure you want to delete? (yes/no): ")

                if confirm.lower() == "yes":

                    products.pop(index)
                    print("Product deleted successfully!")

                else:
                    print("Delete operation cancelled!")

                return

        print("Product not found!")

    except ValueError:
        print("Please enter a valid numeric Product ID.")
