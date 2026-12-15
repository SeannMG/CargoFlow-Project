from models.person import Person

class Customer(Person):

    def __init__(self, customer_id, name, email, phone, company_name):
        super().__init__(name, email, phone)
        self._customer_id = customer_id
        self._company_name = company_name
        self._shipments = []


    

    @property
    def customer_id(self):
        return self._customer_id

    @customer_id.setter
    def customer_id(self, value):
        if not value.strip():
            raise ValueError("Customer ID cannot be empty")

        self._customer_id = value.strip()


    @property
    def company_name(self):
            return self._company_name

    @company_name.setter
    def company_name(self, value):
            if not value.strip():
                raise ValueError("Company name cannot be empty")

            self._company_name = value.strip()


    @property
    def shipments(self):
        return self._shipments

    def add_shipment(self, shipment):
        self._shipments.append(shipment)
        shipment.customer = self



    def display_info(self):
            super().display_info()
            print(f"Company: {self.company_name}")