from models.customer import Customer
from models.employee import Employee
from models.shipment import Shipment
from storage import load_all_data, save_all_data






def customer_menu(customers, employees, shipments):

    while True:
        print("========== CUSTOMER MANAGEMENT ==========")
        print("1. Register Customer")
        print("2. View Customers")
        print("3. Return to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("\n=====REGISTER CUSTOMER=====")
            
            customer_id = input("Enter Customer ID: ")
            name = input("Enter Name: ")
            email = input("Enter Email: ")
            phone = input("Enter Phone: ")
            company_name = input("Enter Company Name: ")

            customer = Customer(
                customer_id,
                name,
                email,
                phone,
                company_name
            )

            customers.append(customer)

            save_all_data(customers, employees, shipments)

            print("\nCustomer registered successfully")

        elif choice == "2":
            print("\n=====REGISTERED CUSTOMER=====")

            if not customers:
                print("No customers registered yet")

            else:
                for customer in customers:
                    print("\n============")
                    print(f"Customer ID: {customer.customer_id}")
                    customer.display_info()

        elif choice == "3":
            print("Returning to Main Menu")
            
            break

        else:
            print("Invalid choice. Please try again")

    
def shipment_menu(customers, employees, shipments):

    while True:
        print("=====SHIPMENT MANAGEMENT=====")
        print("1. Register Shipment")
        print("2. View Shipments")
        print("3. Return to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("Register Shipment")

        elif choice == "2":
            print("View Shipments")

        elif choice == "3":
            print("Returning to Main Menu")
            break

        else:
            print("Invalid choice. Please try again") 



def main_menu():

    customers, employees, shipments = load_all_data()


    while True:
        print("========== CARGOFLOW ==========")
        print("1. Manage Customers")
        print("2. Manage Employees")
        print("3. Manage Shipments")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            customer_menu(customers, employees, shipments)

        elif choice == "2":
            print("You selected Manage Employees")

        elif choice == "3":
            shipment_menu(customers, employees, shipments)

        elif choice == "4":
            print("Exiting CargoFlow")
            break

        else:
            print("Invalid choice. Please try again.")







main_menu()
    
    

    
