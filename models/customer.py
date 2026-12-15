from models.person import Person

class Customer(Person):

    def __init__(self, name, email, phone, company_name):
        super().__init__(name, email, phone)
        self._company_name = company_name
        self._shipments = []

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