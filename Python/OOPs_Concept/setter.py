class Employee:
    def __init__(self, name):
        self.name = name

    @property
    def employee_name(self):
        return self.name

    @employee_name.setter
    def employee_name(self, value):
        if len(value) > 2:
            self.name = value
        else:
            print("Name must contain more than 2 characters")


emp = Employee("Rahul")

emp.employee_name = "Amit"

print(emp.employee_name)