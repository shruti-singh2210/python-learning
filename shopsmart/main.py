
from product_manager import (
    add_product,
    view_products,
    search_product,
    update_product,
    delete_product
)
from customer_manager import (add_customer,view_customers, search_customer, update_customer, delete_customer)
from order_manager import (create_order, view_orders, search_order, update_order_status, cancel_order)




products = []
customers = []
orders = []




def order_menu():
    while True:

        print("\n========== ORDER MANAGEMENT ==========")
        print("1. Create New Order")
        print("2. View All Orders")
        print("3. Search Order")
        print("4. Update Order Status")
        print("5. cancel orders")
        print("5. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            create_order(orders, products, customers)

        elif choice == "2":
            view_orders(orders)

        elif choice == "3":
            search_order(orders)

        elif choice == "4":
            update_order_status(orders)

        elif choice == "5":
            cancel_order(orders)
            

        elif choice == "5":
            break

        else:
            print("Invalid choice!")



def customer_menu():

    while True:

        print("\n========== CUSTOMER MANAGEMENT ==========")
        print("1. Register Customer")
        print("2. view all customer")
        print("3. search all customer")
        print("4. update the customer")
        print("5. delete the customer")
        print("6. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_customer(customers)

        elif choice == "2":
            view_customers(customers)

        elif choice == "3":
            search_customer(customers)

        elif choice == "4" :
            update_customer(customers) 

        elif choice == "5" :
            delete_customer(customers)          


        elif choice == "3":
            break

        else:
            print("Invalid choice!")



def display_menu():
    print("\n================================")
    print("      SHOPSMART MANAGEMENT")
    print("================================")

    print("1. Product Management")
    print("2. Customer Management")
    print("3. Order Management")
    print("4. Sales Reports")
    print("5. Save Data")
    print("6. Exit")


def product_menu():

    while True:

        print("\n========== PRODUCT MANAGEMENT ==========")
        print("1. Add Product")
        print("2. View All Products")
        print("3. Search Product")
        print("4. Update Product")
        print("5. Delete Product")
        print("6. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_product(products)

        elif choice == "2":
            view_products(products)

        elif choice == "3":
            search_product(products)

        elif choice == "4":
            update_product(products)

        elif choice == "5":
            break
        elif choice == "5":
            delete_product(products)

        elif choice == "6":
            break

        else:
            print("Invalid choice!")

def main():

    while True:

        display_menu()

        choice = input("\nEnter your choice: ")

        if choice == "1":
            product_menu()

        elif choice == "2":
            customer_menu()

        elif choice == "3":
            print("Order Management coming soon!")

        elif choice == "4":
            print("Sales Reports coming soon!")

        elif choice == "5":
            print("Save Data functionality coming soon!")

        elif choice == "6":
            print("Thank you for using ShopSmart!")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
