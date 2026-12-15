from models.person import Person

class Employee(Person):

    def __init__(self, name, email, phone, employee_id, job_title):
        super().__init__(name, email, phone)
        self._employee_id = employee_id
        self._job_title = job_title
        self._shipments = []


    @property
    def employee_id(self):
        return self._employee_id

    @employee_id.setter
    def employee_id(self, value):
        if not value.strip():
            raise ValueError("Employee ID cannot be empty")

        self._employee_id = value.strip()

    
    @property
    def job_title(self):
        return self._job_title

    @job_title.setter
    def job_title(self, value):
        if not value.strip():
            raise ValueError("Job title cannot be empty")

        self._job_title = value.strip()


    @property
    def shipments(self):
        return self._shipments

    def add_shipment(self, shipment):
        self._shipments.append(shipment)

    
    def display_info(self):
        super().display_info()
        print(f"Employee ID: {self.employee_id}")
        print(f"Job Title: {self.job_title}")