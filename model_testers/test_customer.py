from models.customer import Customer


customer1 = Customer(
    "John Kamau",
    "john@gmail.com",
    "0712345678",
    "East Africa Logistics"
)

customer1.display_info()

print(customer1.name)
print(customer1.email)
print(customer1.phone)
print(customer1.company_name)

customer1.name = "Peter mwangi"
customer1.email = "peter@gmail.com"
customer1.phone = "0798765432"
customer1.company_name = "kenya Cooking Services"

customer1.display_info()



