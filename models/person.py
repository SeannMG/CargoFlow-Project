class Person:
    
    def __init__(self, name, email, phone):
        self._name = name
        self._email = email
        self._phone = phone

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not value.strip():
            raise ValueError("Name cannot be empty")
        
        self._name = value


    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        if "@" not in value:
            raise ValueError("Invalid email address")

        self._email = value


    @property
    def phone(self):
        return self._phone

    @phone.setter
    def phone(self, value):
        if not value.strip():
            raise ValueError("Phone number cannot be empty")

        self._phone = value


    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Email: {self.email}")
        print(f"Phone: {self.phone}")