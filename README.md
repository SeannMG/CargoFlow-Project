# CargoFlow

## Project Overview

CargoFlow is a simple freight system built using python. It is designed to help manage customers, employees and shipments through a command-line interface (CLI)

The system allows users to register and view customers, register and view employees, create shipments, update shipment statuses and assign employees to shipments.

CargoFlow uses object-oriented programming (OOP) principles and JSON file storage to organize and preserve its data.


## Key Features

### Customer Management
- Register new customers.
- View registered customers.
- Associate customers with their shipments.

### Employee Management
- Register new employees.
- View registered employees.
- Assign employees to shipments.

### Shipment Management
- Register new shipments.
- View shipment details.
- Update shipment statuses.
- Assign multiple employees to shipments.

### Data Storage
- Store customer, employee and shipment information in a JSON file.
- Load saved data when the application starts.
- Save changes made through the CLI


## Technologies Used
- Python 3
- JSON
- Git and GitHub
- Object-Oriented Programming (OOP)
- Command-Line Interface (CLI)


## Installation and Setup

### 1. Clone the repository

git clone https://github.com/SeannMG/CargoFlow-Project.git

### 2. Navigate to the project directory

cd CargoFlow-Project

### 3. Run the application

python3 cli.py


## Object-Oriented Programming Concepts
CargoFlow demonstrates the following OOP concepts:

### Inheritance
The Customer and Employee classes inherit common attributes and methods from ther Person parent class

### Encapsulation
Properties and setters are used to control acces to object attributes and validate data.

### One-to-Many Relationsip
One customer can have multiple shipments, while each shipments belong to one customer.

### Many-to-Many Relationship
One employee can be assigned to mutiple shipments and one shipment can have multiple employees


## Data Persistence
CargoFlow uses JSON file storage to save customer, eployee and shipment information,

The application loads previously saved information when it starts and saves changes whenever are added, updated or assigned.


