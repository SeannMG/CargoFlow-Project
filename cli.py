from models.customer import Customer
from models.employee import Employee
from models.shipment import Shipment
from storage import load_all_data, save_all_data






def customer_menu(customers):

    while True:
        print("========== CUSTOMER MANAGEMENT ==========")
        print("1. Register Customer")
        print("2. View Customers")
        print("3. Return to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("Register Customer")

        elif choice == "2":
            print("View Customers")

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
            customer_menu(customers)

        elif choice == "2":
            print("You selected Manage Employees")

        elif choice == "3":
            print("You selected Manage Shipments")

        elif choice == "4":
            print("Exiting CargoFlow")
            break

        else:
            print("Invalid choice. Please try again.")







main_menu()
    
    

    
