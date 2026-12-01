
def add_customer(customers):

    print("\n========== CUSTOMER REGISTRATION ==========")

    try:
        customer_id = int(input("Enter Customer ID: "))

        # Check duplicate customer ID
        for customer in customers:
            if customer["customer_id"] == customer_id:
                print("Customer ID already exists!")
                return

        name = input("Enter Customer Name: ").strip()
        email = input("Enter Customer Email: ").strip()
        phone = input("Enter Customer Phone: ").strip()

        if not name or not email or not phone:
            print("All fields are required!")
            return

        # Check duplicate email
        for customer in customers:
            if customer["email"].lower() == email.lower():
                print("Email already registered!")
                return

        new_customer = {
            "customer_id": customer_id,
            "name": name,
            "email": email,
            "phone": phone
        }

        customers.append(new_customer)

        print("\nCustomer registered successfully!")

    except ValueError:
        print("Customer ID must be a valid number!")



def view_customers(customers):

    print("\n========== ALL CUSTOMERS ==========")

    if not customers:
        print("No customers registered yet!")
        return

    for customer in customers:

        print("--------------------------------")
        print("Customer ID :", customer["customer_id"])
        print("Name        :", customer["name"])
        print("Email       :", customer["email"])
        print("Phone       :", customer["phone"])

    print("--------------------------------")



def search_customer(customers):

    print("\n========== SEARCH CUSTOMER ==========")

    try:
        search_id = int(input("Enter Customer ID: "))

        for customer in customers:

            if customer["customer_id"] == search_id:

                print("\nCustomer Found!")
                print("--------------------------------")
                print("Customer ID :", customer["customer_id"])
                print("Name        :", customer["name"])
                print("Email       :", customer["email"])
                print("Phone       :", customer["phone"])

                return

        print("Customer not found!")

    except ValueError:
        print("Please enter a valid numeric Customer ID.")



def update_customer(customers):

    print("\n========== UPDATE CUSTOMER ==========")

    try:
        search_id = int(input("Enter Customer ID to update: "))

        for customer in customers:

            if customer["customer_id"] == search_id:

                print("\nCustomer Found!")
                print("Name  :", customer["name"])
                print("Email :", customer["email"])
                print("Phone :", customer["phone"])

                print("\nWhat would you like to update?")
                print("1. Update Name")
                print("2. Update Email")
                print("3. Update Phone")
                print("4. Update All Details")

                choice = input("Enter your choice: ")

                if choice == "1":
                    new_name = input("Enter new name: ").strip()

                    if not new_name:
                        print("Name cannot be empty!")
                        return

                    customer["name"] = new_name

                elif choice == "2":
                    new_email = input("Enter new email: ").strip()

                    if not new_email:
                        print("Email cannot be empty!")
                        return

                    for other in customers:
                        if (other["customer_id"] != search_id
                                and other["email"].lower() == new_email.lower()):
                            print("Email already registered!")
                            return

                    customer["email"] = new_email

                elif choice == "3":
                    new_phone = input("Enter new phone: ").strip()

                    if not new_phone:
                        print("Phone cannot be empty!")
                        return

                    customer["phone"] = new_phone

                elif choice == "4":
                    new_name = input("Enter new name: ").strip()
                    new_email = input("Enter new email: ").strip()
                    new_phone = input("Enter new phone: ").strip()

                    if not new_name or not new_email or not new_phone:
                        print("All fields are required!")
                        return

                    for other in customers:
                        if (other["customer_id"] != search_id
                                and other["email"].lower() == new_email.lower()):
                            print("Email already registered!")
                            return

                    customer["name"] = new_name
                    customer["email"] = new_email
                    customer["phone"] = new_phone

                else:
                    print("Invalid choice!")
                    return

                print("Customer details updated successfully!")
                return

        print("Customer not found!")

    except ValueError:
        print("Please enter a valid numeric Customer ID.")



def delete_customer(customers):
    print("\n========== DELETE CUSTOMER ==========")

    try:
        search_id = int(input("Enter Customer ID to delete: "))

        for index, customer in enumerate(customers):
            if customer["customer_id"] == search_id:

                print("\nCustomer Found!")
                print("Name  :", customer["name"])
                print("Email :", customer["email"])
                print("Phone :", customer["phone"])

                confirm = input(
                    "Are you sure you want to delete? (yes/no): "
                ).strip().lower()

                if confirm == "yes":
                    customers.pop(index)
                    print("Customer deleted successfully!")
                else:
                    print("Delete operation cancelled!")

                return

        print("Customer not found!")

    except ValueError:
        print("Please enter a valid numeric Customer ID.")
