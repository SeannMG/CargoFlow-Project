from models.person import Person

# First create an object called person
person1 = Person("John Kamau", "john@gmail.com", "0712345678")

# Displaying the person's information
person1.display_info()

print(person1.name)
print(person1.email)
print(person1.phone)

person1.name = "Peter Mwangi"
person1.email = "peter@gmail.com"
person1.phone = "0798765432"

person1.display_info()

