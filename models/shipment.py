class Shipment:
    def __init__(self, shipment_id, origin, destination, cargo_description, status, customer):
        self._shipment_id = shipment_id
        self._origin = origin
        self._destination = destination
        self._cargo_description = cargo_description
        self._status = status
        self._customer = customer
        self._employees = []

        

    @property
    def shipment_id(self):
        return self._shipment_id
   
    @shipment_id.setter
    def shipment_id(self, value):
        if not value.strip():
            raise ValueError("Shipment ID cannot be empty")

        self._shipment_id = value.strip()


    @property
    def origin(self):
        return self._origin

    @origin.setter
    def origin(self, value):
        if not value.strip():
            raise ValueError("Origin cannot be empty")

        self._origin = value.strip()


    @property
    def destination(self):
        return self._destination

    @destination.setter
    def destination(self, value):
        if not value.strip():
            raise ValueError("Destination cannot be empty")

        self._destination = value.strip()

    
    @property
    def cargo_description(self):
        return self._cargo_description

    @cargo_description.setter
    def cargo_description(self, value):
        if not value.strip():
            raise ValueError("Cargo description cannot be empty")

        self._cargo_description = value.strip()

    
    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        if not value.strip():
            raise ValueError("Status cannot be empty")

        self._status = value.strip()


    @property
    def customer(self):
        return self._customer

    @customer.setter
    def customer(self, value):
        self._customer = value


    @property
    def employees(self):
        return self._employees

    def add_employee(self, employee):
        self._employees.append(employee)
        employee.add_shipment(self)


    def display_info(self):
        print(f"Shipment ID: {self.shipment_id}")
        print(f"Origin: {self.origin}")
        print(f"Destination: {self.destination}")
        print(f"Cargo Description: {self.cargo_description}")
        print(f"Status: {self.status}")