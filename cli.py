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




def employee_menu(customers, employees, shipments):

    while True:
        print("========== EMPLOYEE MANAGEMENT ==========")
        print("1. Register Employee")
        print("2. View Employees")
        print("3. Return to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("\n=====REGISTER EMPLOYEE=====")

            employee_id = input("Enter Employee ID: ").strip()
            name = input("Enter Name: ").strip()
            email = input("Enter Email: ").strip()
            phone = input("Enter Phone: ").strip()
            job_title = input("Enter Job Title: ").strip()

            employee = Employee(
                name,
                email,
                phone,
                employee_id,
                job_title
            )

            employees.append(employee)

            save_all_data(customers, employees, shipments)

            print("\nEmployee registered successfully!")




        elif choice == "2":
            print("\n===== REGISTERED EMPLOYEES =====")

            if not employees:
                print("No employees registered yet.")

            else:
                for employee in employees:
                    print("\n==========")
                    
                    employee.display_info()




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
        print("3. Update Shipment Status")
        print("4. Assign Employee to Shipment")
        print("5. Return to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("\n===== REGISTER SHIPMENT =====")

            if not customers:
                print("No Customers registered yet. Please register a customer first.")

            else:
                shipment_id = input("Enter Shipment ID: ")
                origin = input("Enter Origin: ")
                destination = input("Enter Destination: ")
                cargo_description = input("Enter Cargo Description: ")
                status = input("Enter Shipment Status: ")


                print("\n===== SELECT CUSTOMER =====")

                for customer in customers:
                    print(f"{customer.customer_id} - {customer.name} ({customer.company_name})")


                customer_id = input("Enter Customer ID: ")

                customer = None

                for item in customers:
                    if item.customer_id == customer_id:
                        customer = item
                        break


                if customer is None:
                    print("Customer not found. Shipment was not registered.")

                else:
                    shipment = Shipment(
                        shipment_id,
                        origin,
                        destination,
                        cargo_description,
                        status,
                        customer
                    )

                    customer.add_shipment(shipment)
                    shipments.append(shipment)

                    save_all_data(customers, employees, shipments)

                    print("\nShipment registered successfully!")




        elif choice == "2":
            print("\n===== REGISTERED SHIPMENTS =====")

            if not shipments:
                print("No Shipments registered yet")

            else:
                for shipment in shipments:
                    print("\n===========")
                    shipment.display_info()
                    print(f"Customer: {shipment.customer.name}")
                    print(f"Customer ID: {shipment.customer.customer_id}")



        elif choice == "3":
            print("\n===== UPDATE SHIPMENT STATUS =====")

            if not shipments:
                print("No shipments registered yet.")

            else:
                shipment_id = input("Enter Shipment ID: ").strip()

                shipment = None

                for item in shipments:
                    if item.shipment_id == shipment_id:
                        shipment = item
                        break


                if shipment is None:
                    print("Shipment not found.")

                else:
                    print(f"\nCurrent Status: {shipment.status}")

                    new_status = input("Enter New Status: ").strip()

                    try:
                        shipment.status = new_status

                        save_all_data(customers, employees, shipments)

                        print("\nShipment status updated successfully!")

                    except ValueError as error:
                        print(f"\nError: {error}")




        elif choice == "4":
            print("\n===== ASSIGN EMPLOYEE TO SHIPMENT =====")

            if not shipments:
                print("No shipment registered yet.")

            elif not employees:
                print("No employees registered yet.")

            else:
                shipment_id = input("Enter Shipment ID: ").strip()


                shipment = None

                for item in shipments:
                    if item.shipment_id == shipment_id:
                        shipment = item
                        break


                if shipment is None:
                    print("Shipment not found.")

                else:
                    print(f"\nShipment: {shipment.shipment_id}")
                    print(f"Origin: {shipment.origin}")
                    print(f"Destination: {shipment.destination}")

                    print("\n===== SELECT EMPLOYEE =====")

                    for employee in employees:
                        print(f"{employee.employee_id} - {employee.name} ({employee.job_title})")

                    employee_id = input("\nEnter Employee Id: ").strip()

                    employee = None

                    for item in employees:
                        if item.employee_id == employee_id:
                            employee = item
                            break

                    if employee is None:
                        print("Employee not found.")

                    elif employee in shipment.employees:
                        print("This employee is already assigned to this shipment.")

                    else:
                        shipment.add_employee(employee)

                        save_all_data(customers, employees, shipments)

                        print(f"\n{employee.name} assigned to shipment {shipment.shipment_id} successfully!")

                    




        elif choice == "5":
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
            employee_menu(customers, employees, shipments)

        elif choice == "3":
            shipment_menu(customers, employees, shipments)

        elif choice == "4":
            print("Exiting CargoFlow")
            break

        else:
            print("Invalid choice. Please try again.")







main_menu()
    
    

    
