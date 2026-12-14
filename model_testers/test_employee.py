from models.employee import Employee

employee1 = Employee(
    "James mwangi",
    "james@gmail.com",
    "0712345678",
    "EMP001",
    "Operations Manager"
)

employee1.display_info()


print(employee1.name)
print(employee1.email)
print(employee1.phone)
print(employee1.employee_id)
print(employee1.job_title)


employee1.name = "David kamau"
employee1.email = "david@gmail.com"
employee1.phone = "0798765432"
employee1.employee_id = "EMP002"
employee1.job_title = "Finance Manager"

employee1.display_info()

print("\nTesting employee ID validation:")

try:
    employee1.employee_id = ""
except ValueError as e:
    print(e)