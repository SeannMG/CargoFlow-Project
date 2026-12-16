import json
from models.customer import Customer
from models.employee import Employee
from models.shipment import Shipment


def load_data():
    with open("data/cargoflow.json", "r") as file:
        data = json.load(file)

    return data



def save_data(data):
    with open("data/cargoflow.json", "w") as file:
        json.dump(data, file, indent=4)



def customer_to_dict(customer):
     return {
        "customer_id": customer.customer_id,
        "name": customer.name,
        "email": customer.email,
        "phone": customer.phone,
        "company_name": customer.company_name
        
     }



def employee_to_dict(employee):
    return {
        "name": employee.name,
        "email": employee.email,
        "phone": employee.phone,
        "employee_id": employee.employee_id,
        "job_title": employee.job_title
    }



def shipment_to_dict(shipment):
    return {
        "shipment_id": shipment.shipment_id,
        "origin": shipment.origin,
        "destination": shipment.destination,
        "cargo_description": shipment.cargo_description,
        "status": shipment.status,
        "customer_id": shipment.customer.customer_id,
        "employee_ids": [employee.employee_id for employee in shipment.employees]
    }




def customer_from_dict(data):
    return Customer(
        data["customer_id"],
        data["name"],
        data["email"],
        data["phone"],
        data["company_name"]
    )



def employee_from_dict(data):
    return Employee(
        data["name"],
        data["email"],
        data["phone"],
        data["employee_id"],
        data["job_title"]

    )



def shipment_from_dict(data, customers, employees):
    customer =  None

    for item in customers:
        if item.customer_id == data["customer_id"]:
            customer = item
            break

    shipment = Shipment(
        data["shipment_id"],
        data["origin"],
        data["destination"],
        data["cargo_description"],
        data["status"],
        customer
    )

    customer.add_shipment(shipment)

    
    for employee_id in data["employee_ids"]:
        for employee in employees:
            if employee.employee_id == employee_id:
                shipment.add_employee(employee)
                break

    return shipment




def load_all_data():
    data = load_data()

    customers = []

    for item in data["customers"]:
        customer = customer_from_dict(item)
        customers.append(customer)


    employees = []
    
    for item in data["employees"]:
        employee = employee_from_dict(item)
        employees.append(employee)



    shipments = []

    for item in data["shipments"]:
        shipment = shipment_from_dict(item, customers, employees)
        shipments.append(shipment)


    return customers, employees, shipments



def save_all_data(customers, employees, shipments):

    customer_data = []

    for customer in customers:
        item = customer_to_dict(customer)
        customer_data.append(item)



    employee_data = []

    for employee in employees:
        item = employee_to_dict(employee)
        employee_data.append(item)



    shipment_data = []

    for shipment in shipments:
        item = shipment_to_dict(shipment)
        shipment_data.append(item)



    data = {
        "customers": customer_data,
        "employees": employee_data,
        "shipments": shipment_data

    }

    save_data(data)
